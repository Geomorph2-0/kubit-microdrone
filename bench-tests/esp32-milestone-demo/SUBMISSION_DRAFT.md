# Milestone 1 submission draft

Use this only after recording the actual bench result. Replace bracketed
details with observed values and working links; remove any claim the video
does not show.

## Public post

Kubit first power-on bench test: our ESP32 reads the HW-123 motion sensor and
commands one brushed motor through an AO3400 driver, with the propeller off.
This is one working part of the prototype, not a flight test. [Observed result:
sensor response, motor response, supply voltage/current.] @Microscale
#BuildNigeria2026 #BNOpen

Video: [PUBLIC VIDEO LINK]

## Milestone page fields

Public post link: [PUBLIC POST LINK]

Approximately 60-second video link: [PUBLIC VIDEO LINK]

What works: The ESP32 streams HW-123 accelerometer readings with the existing
bench correction and startup-zeroed gyro readings; [one motor responds to
serial PWM commands and stops at the time limit, if shown in the video].

What changed and why: We replaced an AO3400 that let the motor spin during
reset; the replacement held the motor off during reset. We combined the sensor
readout and bounded motor control to demonstrate one real bench subsystem.

What is next: Measure motor current and driver temperature, validate the
sensor correction under motor vibration, then integrate and test the remaining
motor channels before restrained flight work.

The accelerometer correction remains a candidate because the stationary
six-face acceptance was inconclusive. The startup gyro zero is a session
estimate. Do not describe either as a completed flight calibration.
