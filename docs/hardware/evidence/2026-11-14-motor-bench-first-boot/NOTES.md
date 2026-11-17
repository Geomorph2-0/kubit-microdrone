# Kubit motor bench image, first flash and boot (14 Nov 2026, Africa/Lagos)

Source: terminal text pasted by the user in chat (flash output and idf monitor
output). This is a transcript excerpt, not a saved capture file, and the full
monitor output was not stored.

Image: `esp-drone/build-kubit-motor-bench` (E36), USB-forward pin map
M1 GPIO13, M2 GPIO32, M3 GPIO19, M4 GPIO4. Port `/dev/ttyUSB0`, motor supply
reported OFF, props OFF. The first flash attempt failed with "No serial data
received"; it succeeded after the user held BOOT while resetting.

## Reported (user-pasted)
- esptool: ESP32-D0WD-V3 rev v3.1, 4 MB; bootloader, partition table and app
  written, "Hash of data verified" for all three.
- Boot: app compile time Nov 14 2026 13:03:34, SoftAP
  `ESP-DRONE_F42DC9710A7D`, IP 192.168.43.42, UDP port 2390.
- `I2C 0 master bus initialized (SDA=21, SCL=22)`, `MPU6050 I2C connection [OK]`.
- `KUBIT motor bench: cap 30%, max run 5000 ms, props OFF`; `kubitStop` task running.
- Test results in the log: transport, pm, worker, system, configblock, comm,
  crtp, commander, stabilizer, estimator = 1; sound and mem = 0 (no buzzer, no
  one-wire memory; expected).
- After the user typed `s`: `KUBIT MOTORS LATCHED OFF: serial stop. Reset to clear.`

## Limits
- No motor supply, no motor ran, no phone/cfclient link tested, no 5 s run cap
  or 2 s link-timeout test, no reset off-state check on the new pins.
- The monitor output began with repeated ROM `rst:ets` lines before the
  bootloader banner. Cause not established (may be monitor attach/reset);
  the board then booted normally.
- I2C pull-up warning printed once; the module has its own pull-ups.

## Follow-up, same day: reset loop and fix (user-pasted monitor log)
- First cfclient connect stalled at the memory-list request (`Resending for
  pattern (76, 1)`), and the board then rebooted in a loop: `CRTP RX queue full,
  Port: 4` then `abort()` in `crtpRxTask` (crtp.c:192). The loop stopped when the
  user cancelled the connect.
- Cause (found by reading source, not measured on hardware): the profile sets
  `BUZZER_ON=n`, so `soundTest()` returns false (`soundTest = 0`), the start-up
  self-test fails, `systemStart()` is never called, and the MEM task (which waits
  for it) never drained port 4.
- Fix: `system.c` now counts `soundTest()` only when `CONFIG_BUZZER_ON` is set.
  Rebuilt (17 % free) and flashed by the user (not by Claude).
- User-reported afterwards: cfclient connects again and shows values. Not stored
  as a capture; which values, for how long, and whether any reset occurred were
  not stated.
- Network note: the laptop was kept online through USB phone tethering while its
  Wi-Fi joined the drone SoftAP (`192.168.43.42`).
