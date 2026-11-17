#!/usr/bin/env python3
"""Preserve a correction-trial serial log and operator pose markers.

Run with the ESP-IDF Python environment (pyserial required). Type a pose label
and Enter to mark it; type STOP to finish. Opening resets the board once so
startup is included. Does not flash firmware or issue sensor commands.
Use --no-reset to open with DTR/RTS deasserted and omit the explicit reset.
USB-driver signal transients at port open are not independently measured.
"""
import argparse
import datetime as dt
import json
from pathlib import Path
import re
import select
import sys
import time

import serial


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", default="/dev/ttyUSB0")
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--minutes", type=float, default=20)
    parser.add_argument("--no-reset", action="store_true",
                        help="Deassert DTR/RTS before open; do not request a reset.")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=False)
    latest_ms = None
    start = time.monotonic()
    last_print = start
    pending = b""
    connection = serial.Serial(
        None if args.no_reset else args.port, 115200, timeout=0.1, exclusive=True
    )
    if args.no_reset:
        connection.dtr = False
        connection.rts = False
        connection.port = args.port
        connection.open()
    with (args.output_dir / "serial.log").open("xb") as raw, (
        args.output_dir / "markers.jsonl"
    ).open("x") as markers, connection as port:
        def mark(label):
            item = {"label": label, "utc": dt.datetime.now(dt.timezone.utc).isoformat(),
                    "elapsed_s": round(time.monotonic() - start, 3),
                    "latest_device_ms": latest_ms}
            markers.write(json.dumps(item) + "\n")
            markers.flush()
            print("MARK " + json.dumps(item), flush=True)

        if args.no_reset:
            mark("capture_start; no explicit reset requested; port-open transients unmeasured")
        else:
            port.dtr = False
            port.rts = True
            time.sleep(0.1)
            port.reset_input_buffer()  # Discard pre-session bytes while held in reset.
            port.rts = False
            mark("capture_start; intentional reset to capture startup")
        try:
            while time.monotonic() - start < args.minutes * 60:
                chunk = port.read(port.in_waiting or 1)
                if chunk:
                    raw.write(chunk)
                    raw.flush()
                    pending += chunk
                    while b"\n" in pending:
                        line, pending = pending.split(b"\n", 1)
                        text = line.decode("utf-8", errors="replace").strip()
                        timestamp = re.search(r"\((\d+)\)", text)
                        if timestamp:
                            latest_ms = int(timestamp[1])
                        if "raw_accel[g]=" not in text or time.monotonic() - last_print >= 5:
                            print(text, flush=True)
                            last_print = time.monotonic()
                if select.select([sys.stdin], [], [], 0)[0]:
                    command = sys.stdin.readline()
                    if not command:
                        mark("stdin closed")
                        break
                    command = command.strip()
                    if command:
                        mark(command)
                    if command == "STOP":
                        break
            else:
                mark("capture time limit reached")
        except KeyboardInterrupt:
            mark("operator interrupt")
        finally:
            mark("capture_end")
    print(f"Saved capture to {args.output_dir}", flush=True)


if __name__ == "__main__":
    main()
