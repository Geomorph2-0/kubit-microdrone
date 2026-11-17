# Original HW-123, soldered assembly identification — 7 November 2026

Joseph removed the GY-87 and reinstalled the original HW-123, now soldered and
fixed to the top of the ESP32. Same wiring configuration reported; INT19 presumed
still disconnected and unused by this diagnostic. USB only confirmed before
motion testing. GY-87 fault cause remains unresolved; its photograph request is
superseded by this module change.

One intentional ESP32 reset captured the installed `kubit_i2c_identify` scanner.
All three scans: ACK at 0x68, WHO_AM_I=0x68, 1 ACK / 111 no-ACK / 0 transport errors.
No motion data or sensor configuration writes in this capture. This establishes
basic communication and expected identity, not calibration or vibration acceptance.

Raw files: [serial.log](serial.log), [markers.jsonl](markers.jsonl).
