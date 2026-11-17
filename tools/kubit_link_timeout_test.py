#!/usr/bin/env python3
"""Kubit ESP-Drone setpoint-timeout (link-loss) bench test. PROPS OFF.

Drives ALL FOUR motors at once through the normal thrust-setpoint path, then
stops sending setpoints while keeping the Wi-Fi link open, and measures how long
the firmware takes to command zero. ESP-Drone's commander watchdog levels the
attitude after 500 ms and commands zero thrust after 2000 ms without a setpoint.
The firmware's bench cap (30 % duty) and serial 's' stop still apply.

Usage (cfclient CLOSED, laptop on the ESP-DRONE Wi-Fi, fuse fitted):
    source .venv/bin/activate
    python tools/kubit_link_timeout_test.py --fuse-fitted
    python tools/kubit_link_timeout_test.py --fuse-fitted --thrust 14000 --send-seconds 1.5

Phases: unlock (thrust 0) -> send thrust for --send-seconds at 20 Hz -> stop
sending (link stays open) -> watch motor.m1..m4 until all four read 0 or the
safety net triggers 3.0 s after the last setpoint. The script then ALWAYS sends
thrust 0 and writes system.forceArm=0 (also on Ctrl+C or an error).

Expected: motors keep running about 2 s after the last setpoint, then drop to 0.
Worst case total on-time stays below the firmware's 5 s run cap.
Note: the logged motor.mN values are the mixer outputs before the firmware's
30 % cap, so they can read higher than the pins actually output.
"""
import argparse
import sys
import time

import cflib.crtp
from cflib.crazyflie import Crazyflie
from cflib.crazyflie.log import LogConfig

URI = "udp://192.168.43.42:2390"
MAX_THRUST = 19000          # about 29 % of full scale
MAX_SEND_SECONDS = 2.0
SAFETY_NET_SECONDS = 3.0    # after the last setpoint
SEND_PERIOD = 0.05          # 20 Hz


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--thrust", type=int, default=15000,
                    help=f"setpoint thrust, 1..{MAX_THRUST} (default 15000)")
    ap.add_argument("--send-seconds", type=float, default=1.5,
                    help=f"how long to send setpoints, 0.5..{MAX_SEND_SECONDS} (default 1.5)")
    ap.add_argument("--fuse-fitted", action="store_true",
                    help="required: confirms a fuse or current limit is in the battery lead")
    args = ap.parse_args()

    if not args.fuse_fitted:
        sys.exit("Refusing to run: this drives all four motors at once. Fit a 2 A "
                 "fast-blow fuse (or current limit) in the battery + lead, props "
                 "off, then add --fuse-fitted.")
    if not 0 < args.thrust <= MAX_THRUST:
        sys.exit(f"--thrust must be 1..{MAX_THRUST}")
    if not 0.5 <= args.send_seconds <= MAX_SEND_SECONDS:
        sys.exit(f"--send-seconds must be 0.5..{MAX_SEND_SECONDS}")

    cflib.crtp.init_drivers()
    cf = Crazyflie()
    ready = {"ok": False}
    cf.fully_connected.add_callback(lambda u: ready.__setitem__("ok", True))
    cf.open_link(URI)
    t0 = time.time()
    while not ready["ok"] and time.time() - t0 < 20:
        time.sleep(0.2)
    if not ready["ok"]:
        cf.close_link()
        sys.exit("could not connect")

    samples = []  # (monotonic time, m1, m2, m3, m4, cmd_thrust, actuatorThrust)

    def on_log(timestamp, data, logconf):
        samples.append((time.monotonic(), data["motor.m1"], data["motor.m2"],
                        data["motor.m3"], data["motor.m4"],
                        data["controller.cmd_thrust"],
                        data["controller.actuatorThrust"]))

    lc = LogConfig(name="kubit_motors", period_in_ms=50)
    for name in ("motor.m1", "motor.m2", "motor.m3", "motor.m4"):
        lc.add_variable(name, "uint32_t")
    for name in ("controller.cmd_thrust", "controller.actuatorThrust"):
        lc.add_variable(name, "float")
    cf.log.add_config(lc)
    lc.data_received_cb.add_callback(on_log)

    last_send = None
    p = cf.param
    try:
        lc.start()
        time.sleep(0.5)
        print("arming (system.forceArm=1) and unlocking with thrust 0")
        p.set_value("system.forceArm", "1")
        for _ in range(10):
            cf.commander.send_setpoint(0, 0, 0, 0)
            time.sleep(SEND_PERIOD)

        print(f"sending thrust {args.thrust} for {args.send_seconds} s at 20 Hz")
        t_end = time.monotonic() + args.send_seconds
        while time.monotonic() < t_end:
            cf.commander.send_setpoint(0, 0, 0, args.thrust)
            last_send = time.monotonic()
            time.sleep(SEND_PERIOD)

        print("setpoints STOPPED (link stays open); watching motor outputs")
        stopped_at = None
        deadline = last_send + SAFETY_NET_SECONDS
        next_ping = 0.0
        while time.monotonic() < deadline:
            time.sleep(0.05)
            now = time.monotonic()
            if now >= next_ping:
                # Harmless parameter read: keeps outgoing traffic flowing so the
                # laptop's Wi-Fi does not idle. It does NOT touch the setpoint
                # watchdog (only setpoint packets do).
                try:
                    p.request_param_update("system.forceArm")
                except Exception:
                    pass
                next_ping = now + 0.1
            recent = [s for s in samples if s[0] > last_send]
            if recent and all(v == 0 for v in recent[-1][1:5]):
                stopped_at = recent[-1][0]
                # confirm it stays at zero for a moment
                time.sleep(0.3)
                break

        end_t = time.monotonic()
        last_sample_age_total = (samples[-1][0] - last_send) if samples else None
        stream_dead = (not samples) or (end_t - samples[-1][0] > 0.5)
        if stopped_at is None and stream_dead:
            print("RESULT: INCONCLUSIVE. The log stream went silent "
                  f"{last_sample_age_total:+.2f} s after the last setpoint, so the "
                  "motor state after that is UNKNOWN. This is a data gap, not proof "
                  "the watchdog failed. Possible causes: board reset or brown-out, "
                  "Wi-Fi drop or power-save. Check the serial monitor for a reboot.")
        elif stopped_at is None:
            print("RESULT: motors did NOT reach 0 within "
                  f"{SAFETY_NET_SECONDS:.1f} s of the last setpoint although log data "
                  "kept arriving. Safety net will stop them now. The watchdog did "
                  "not behave as expected.")
        else:
            print(f"RESULT: motor outputs reached 0 about "
                  f"{stopped_at - last_send:.2f} s after the last setpoint "
                  "(expected about 2.0 s).")
        print("timeline (seconds relative to the LAST setpoint; negative = while sending):")
        print("   t     m1     m2     m3     m4  cmd_thrust  actuatorThrust")
        shown = None
        for smp in samples:
            rel = smp[0] - last_send
            if shown is not None and rel - shown < 0.1:
                continue
            if rel < -0.6:
                continue
            shown = rel
            print(f"{rel:6.2f} {smp[1]:6d} {smp[2]:6d} {smp[3]:6d} {smp[4]:6d} "
                  f"{smp[5]:10.0f} {smp[6]:14.0f}")
        print(f"log samples received: {len(samples)}")
        peaks = [max((s[i] for s in samples), default=0) for i in range(1, 5)]
        print("peak logged mixer outputs m1..m4:", peaks)
    finally:
        print("stopping: thrust 0, forceArm=0")
        try:
            for _ in range(5):
                cf.commander.send_setpoint(0, 0, 0, 0)
                time.sleep(0.05)
            p.set_value("system.forceArm", "0")
            time.sleep(0.5)
        except Exception as exc:
            print("WARNING during shutdown:", exc)
        try:
            lc.stop()
        except Exception:
            pass
        cf.close_link()
        time.sleep(1)
    print("done")


if __name__ == "__main__":
    main()
