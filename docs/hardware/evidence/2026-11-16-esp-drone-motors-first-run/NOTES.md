# ESP-Drone motor bench image: first motor runs (16 Nov 2026, Africa/Lagos)

Source: user's pasted terminal output (script prints and idf monitor log) and
chat report. Not a saved capture. Follows E38/E39.

Image: `esp-drone/build-kubit-motor-bench` (self-test fix, USB-forward pins
M1 GPIO13, M2 GPIO32, M3 GPIO19, M4 GPIO4), flashed by Claude to
`/dev/ttyUSB0` with the motor supply off (user-approved). Laptop on the drone
SoftAP (`192.168.43.42`) with internet through USB tethering. Props off.

## Reported
- `tools/kubit_motor_test.py <motor> 16000 2` (about 24 % duty, 2 s) was run
  M1 x4, M2 x2, M3 x1, M4 x1. User: "all motors ran fine" and no ESP32 reset was
  needed between runs.
- Monitor shows boot to `systemStart`, `Ready to fly`, `KUBIT motor bench: cap 30%`,
  and no `KUBIT MOTORS LATCHED OFF` and no reboot during the runs.
- Ping to the board 6-15 ms before the runs.

## Reported later, 16 Nov
- Serial `s` works on this image: user-pasted monitor shows
  `KUBIT MOTORS LATCHED OFF: serial stop. Reset to clear.` about 7 s after the
  script's connect line. Which motor, how long the motor ran before `s`, and
  whether it stopped at once were not described.
- A first attempt at a 7 s run was refused by the script (limit 4 s without
  `KUBIT_ALLOW_LONG=1`); no motor ran.

## Observed in the log (Claude's reading)
- Each script run adds one `udp packet cksum unmatched` line. That fits the
  client's connect hello packet failing the checksum (it is encoded as text), so
  it is expected and harmless.
- A few lines of garbage characters appear in the monitor around the runs; cause
  not established (possibly electrical noise on the serial line while motors run).
- The monitor printed `Checksum mismatch between flashed and built applications`.
  The flashed ELF SHA256 matches the earlier fixed image; the mismatch likely
  means the monitor was started against a different build directory. Not
  checked.

## Not reported (open)
- Spin direction on this image, fuse or resistor, supply voltage and current.
- Whether any run was audibly or visibly different between motors.
- The 5 s cap and the link-loss stop **on this image**.
- Note: `motorPowerSet` writes bypass ESP-Drone's setpoint timeout, so a link
  loss while `enable=1` is only bounded by the 5 s cap. The 2 s link timeout
  applies to normal setpoint (thrust) control, which has not been tested.
