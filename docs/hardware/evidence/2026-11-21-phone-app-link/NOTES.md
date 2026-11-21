# Phone-app link test, motor bench image (21 Nov 2026, Africa/Lagos)

Source: the user's chat reports only. No capture, screenshot or log file.

## Action (Claude-run, user-approved)
- Reflashed `esp-drone/build-kubit-motor-bench` (built 14 Nov 13:44, esp-drone
  commit 2e7edf4) to `/dev/ttyUSB0`, replacing the earlier copy of the same
  profile. First attempt at 460800 baud failed before any write ("No serial data
  received"); second at 115200 baud completed and esptool verified the hashes.
  Motor supply and props off by the user's confirmation.

## Reported (user)
- The ESP-DRONE SoftAP appeared in the phone's Wi-Fi list.
- Phone (user, later message): Android, Samsung S22+. Phone connected; "all steps worked": join, app connect, attitude readout
  moving with board tilt, control values changing, and thrust zeroing after the
  app/Wi-Fi was closed (link-loss stop).

## Not recorded
- App name and version, Android OS version.
- Measured link-loss time, any disconnects, latency or range.
- Whether the thrust command reached the firmware as nonzero motor output: motor
  supply was off, so no motor movement was possible or observed.

## Limits
- User-reported, single session, props off, motor supply off. Not a flight or
  propulsion result.
