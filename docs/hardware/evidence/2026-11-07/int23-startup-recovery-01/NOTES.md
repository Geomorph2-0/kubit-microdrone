# Startup recovery after confirmed USB power cycle — 7 November 2026

User confirmed unplugging USB for five seconds, reconnecting, resting flat and
hands-free with USB only. USB serial reappeared as /dev/ttyUSB0.
One normal capture-tool startup reset still produced non-text serial bytes;
no readable boot, I2C, calibration or attitude message. Recorder stopped normally
before any movement instruction. No flash or firmware change.

A single run of the existing tools/esp32_clock_check.py then communicated with
the ESP32 ROM loader at 115200 baud. It identified ESP32-D0WD-V3 revision3.1.
Three UART-divider estimates were 40.435 MHz; ROM-calibration estimates were
39.419, 39.419 and 39.397 MHz. These support nominal40 MHz, not an independently
measured frequency. No clock selection, flash write or eFuse write occurred.
The utility hard-reset the controller afterward. Raw command output preserved.

Next read uses deasserted DTR/RTS with no explicit reset to check serial output
following the successful ROM interaction. Its result is saved separately.
The current attempt does not establish sensor health or resolve the prior I2C fault.
