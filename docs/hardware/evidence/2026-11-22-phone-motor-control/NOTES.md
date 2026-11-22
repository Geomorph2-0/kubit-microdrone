# Phone control of four motors, phone-bench image (22 Nov 2026, Africa/Lagos)

Source: user's chat report only. No capture, video file or log saved here.

## Action
- Built `esp-drone/build-kubit-phone-bench` (`CONFIG_KUBIT_PHONE_BENCH`: serial console a/d/m/all/?, phone thrust to all four motors once armed by serial `a`; 30 % cap, 5 s run cap, serial `s`, ~2 s link timeout kept). Build only: 14 % app partition free.
- Flashed to `/dev/ttyUSB0` at 115200 baud, replacing `build-kubit-motor-bench` (esptool hash verified). Firmware changes are uncommitted in `esp-drone` (kubit/main) at the time of writing.

## Reported (user)
- "The drone now works and can be controlled from the phone."

## Not recorded
- Propeller state (props-off is the rule; not stated), supply current limit, fuse, motor current/temperature.
- Which serial commands were used, per-motor behaviour, link-loss stop time, run-cap latch and re-arm.
- Any video, photo or log. Not a flight or thrust result.
- Regression build of the older motor-bench profile and the host test were interrupted, not completed.
