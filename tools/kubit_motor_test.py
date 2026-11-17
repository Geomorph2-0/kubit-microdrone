#!/usr/bin/env python3
"""Kubit single-motor bench test over the ESP-Drone Wi-Fi link. PROPS OFF.

Usage (cfclient CLOSED, laptop on the ESP-DRONE Wi-Fi):
    source .venv/bin/activate
    python tools/kubit_motor_test.py 1 8000 3     # motor 1, value 8000, 3 s

Sets system.forceArm=1, motorPowerSet.mN=value, motorPowerSet.enable=1, waits,
then ALWAYS writes enable=0, mN=0, forceArm=0 (also on Ctrl+C or an error).
The firmware still applies its own caps (30 % duty, 5 s run, serial 's').
Hard limits here: value <= 19000 (about 29 %), duration <= 4 s. For the 5 s
run-cap test only, set KUBIT_ALLOW_LONG=1 to allow up to 8 s.
"""
import sys
import time

import cflib.crtp
from cflib.crazyflie import Crazyflie

URI = "udp://192.168.43.42:2390"
MAX_VALUE = 19000
import os
MAX_SECONDS = 8.0 if os.environ.get("KUBIT_ALLOW_LONG") == "1" else 4.0


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    motor = int(sys.argv[1])
    value = int(sys.argv[2])
    seconds = float(sys.argv[3])
    if motor not in (1, 2, 3, 4):
        sys.exit("motor must be 1..4")
    if not 0 < value <= MAX_VALUE:
        sys.exit(f"value must be 1..{MAX_VALUE}")
    if not 0 < seconds <= MAX_SECONDS:
        sys.exit(f"seconds must be >0 and <= {MAX_SECONDS}")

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

    p = cf.param
    name = f"motorPowerSet.m{motor}"
    try:
        print(f"arming, motor {motor} = {value} for {seconds} s")
        p.set_value("system.forceArm", "1")
        p.set_value(name, str(value))
        time.sleep(0.3)
        p.set_value("motorPowerSet.enable", "1")
        time.sleep(seconds)
    finally:
        print("stopping")
        for k, v in (("motorPowerSet.enable", "0"), (name, "0"),
                     ("system.forceArm", "0")):
            try:
                p.set_value(k, v)
                time.sleep(0.3)
            except Exception as exc:  # keep trying the rest
                print("WARNING could not write", k, exc)
        time.sleep(0.5)
        cf.close_link()
        time.sleep(1)
    print("done")


if __name__ == "__main__":
    main()
