# INT23 startup retry after inspection — 7 November 2026

Joseph confirmed checking the unpowered assembly and reconnecting USB, flat and
hands-free. One fresh startup retry was authorized. Same installed slow INT23
candidate, no reflash, one intentional ESP32 reset at capture open, 115200 baud.

Two-minute capture received 145524 bytes, with no newline bytes. Data contain
repeated non-text byte patterns; no readable boot banner, calibration message,
I2C result, attitude row or read counter can be established. Do not interpret
absence of parsed error messages as a successful startup or zero sensor faults.
No rate/identity/interrupt-delivery conclusion can be drawn from this attempt.
Underlying UART/power/startup condition remains unresolved.

Raw bytes and capture markers preserved. Time-limit/capture_end markers present;
recorder closed normally. No further automatic resets or flashes were attempted.
The earlier E27 timeout remains recorded separately. Controlled tilt/return is
still incomplete. Physical inspection and readable startup are required before
resuming the motion test; the present report task continues independently.
