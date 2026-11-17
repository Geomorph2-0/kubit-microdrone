# Correction trial 01 — interrupted, not accepted

5 November 2026, Africa/Lagos. Captured directly from `/dev/ttyUSB0` using
`tools/capture_hw123_trial.py`; raw bytes are preserved in `serial.log` and
operator markers in `markers.jsonl`.

The ESP32-D0WD-V3 revision 3.1 reported 40 MHz and 4 MB flash. The prepared
183040-byte correction image was flashed successfully; esptool verified each
written image. Application SHA-256 before flashing:
`cd95573ccb10464c8fd6e75d7b253d9e996ecd8b91c7009cd58cbf75349e4232`.
Runtime confirmed the 5 November candidate and sensor address/identity 0x68.
The image retains its existing 2 MB partition configuration on the 4 MB device.

Acquisition reported 297 valid samples, zero detected all-six-zero payloads,
then five consecutive transport failures beginning around device time 60.05 s.
The bus reported NACKs and reads returned `ESP_ERR_INVALID_STATE`. Acquisition
stopped at 60.943 s as designed. Significant motion preceded the failures;
the specific electrical cause is unknown. No labelled six-pose validation was
completed. Do not accept calibration from this attempt.

The log also preserves repeated partial text before the first complete boot
sequence, during capture startup/reset. Its origin is unresolved; do not count
those fragments as independent confirmed hardware resets. The next capture
clears pre-session input while the board is intentionally held in reset.

The user subsequently confirmed unplugging USB, checking/reseating connections,
and reconnecting with the module supported component side up. No specific
faulty jumper/contact was identified. Retry evidence is in the separate
`correction-trial-02` directory; this original capture is retained unchanged.
