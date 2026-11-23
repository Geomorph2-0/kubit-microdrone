# Milestone 2 submission draft (22 Nov 2026, due 23:59 Africa/Lagos)

**Updated 22 Nov: phone control of four motors added (E45, user-reported).**

**Superseded 23 Nov: the user reports Milestone 2 was submitted on 22 Nov (E47). This file is the unsent draft, kept for record.**

**Status: draft only. Nothing here has been posted, sent or submitted.** Joseph/the team
post and submit at the forge link in the Microscale reminder. Every claim below is
traced to the [tracker](PROJECT_TRACKER.md) (E40–E44); all hardware results are
user-reported, propellers off, motor supply current-limited, no saved capture.

## 1. Three lines (paste into the submission)

1. **What works:** the phone app connects over the drone's Wi-Fi and now controls all four AO3400 motor channels on the ESP-Drone firmware (user-reported, bench, no flight); a serial console can drive each motor; serial stop, a ~2 s link-loss stop and a 5 s run cap each stopped the motors once (user-reported).
2. **What changed and why:** the phone could connect but not drive motors because the firmware boots disarmed; we added a bench image with an explicit serial arm step and direct phone thrust to all four motors; re-pinned motors for USB-forward
   mounting; replaced a failed MOSFET and corrected a reversed diode on one channel.
3. **What is next:** confirm fuse, gate resistors and diode orientation on every
   channel, measure motor current and temperature, print the frame, pass the
   props-on gates, run beginner tester sessions, then attempt a controlled manual
   flight before the 6 Dec final pack.

## 2. Missing items (say this in the submission)

- **No flight yet.** Phone-controlled motor demo is on the bench; state your propeller status honestly (props-off is our safety rule).
- **Frame is not printed** (parametric CAD only).
- **Buyer response: [none recorded yet — replace with the buyer's words, whether they
  would pay and how much, or state that the session is still to be scheduled].**
- Hardware results are user-reported; no motor current or temperature measured.

## 3. Public post draft (edit, then post yourself)

> Kubit update: our ESP32 microdrone now has all four motor channels controlled from a phone app over Wi-Fi on ESP-Drone firmware (bench test, no flight yet) while we finish safety checks. Next: current/temperature tests, printed frame, first
> tester sessions. Built on open-source ESP-Drone/Crazyflie work.
> @Microscale #BuildNigeria2026 #BNOpen
> [attach video]

Check the Microscale handle/tag format on the platform before posting. No flight is claimed.

## 4. ~2 minute video shot list (props off, say so on camera)

| Time | Shot | Say |
|---|---|---|
| 0:00–0:15 | Whole bench: board, four MOSFET channels, four motors, battery lead | "Kubit microdrone bench, propellers off." |
| 0:15–0:45 | Phone: join ESP-DRONE Wi-Fi, open app, attitude readout moving as the board is tilted | "Phone app connects; attitude from the MPU-6050." |
| 0:45–1:20 | Phone thrust slider spinning all four motors (arm with serial `a` first), directions visible (M1/M3 CCW, M2/M4 CW) | "Four channels, expected directions, duty capped at 30 %." |
| 1:20–1:45 | Serial `s` stop, then link loss (close the app) and motors stop | "Safety stops: serial stop and link-loss stop." |
| 1:45–2:00 | Talk to camera | The three lines above, including what is missing. |

Safety: motor supply is your step, current-limited, props off, supply off when
flashing. Nothing needs reflashing for this video.

## 5. Buyer evidence fallback (you send; I do not message anyone)

Message to a possible buyer/parent/teacher, tonight:

> Hi, we are building Kubit, a low-cost educational microdrone kit for students
> in Nigeria. Could you look at this 1-minute video/photo and reply with: would
> you buy it for a class or child, and what price would you pay? A voice note
> or short message is enough; we will quote your words in our Build Nigeria
> milestone.

Record: screenshot of their reply (with their permission to quote), or a short
video. If no reply arrives by submission time, submit anyway and state it as missing.
