# Gate status: user statements and decisions (23 Nov 2026, Africa/Lagos)

Source: user's chat statements only. No inspection record, photo, measurement or capture.

## Reported (user)
- **Flyback diode orientation: considered done.** Basis given: all four motors work, which a reversed diode would prevent (the 14 Nov M3 failure was a reversed diode, E38). This is an inference from operation. No per-channel inspection of M1/M2/M4 is recorded.
- **Reset off-state: considered done.** User reports all motors remain off while the board resets. Not itemised per pin, not captured, no number of resets stated.

## Decision (user)
- **Fuse check and 150 ohm gate-resistor check: discarded by the user.** These are removed from the user's gate list, not passed. Neither was ever confirmed fitted (E38, E41 `--fuse-fitted` is a self-assertion; 0 ohm gate-to-GPIO read on 14 Nov). The remaining risk is unprotected battery wiring (no overcurrent protection) and unlimited gate-drive current from the GPIO into the AO3400.
- `CLAUDE.md` Hardware safety rules still list the fuse and gate resistors; not edited here. Owner to decide whether to change them.

## Still open
Current and temperature (T22), fault stops other than the three observed once (T31), loaded propulsion (T23), combined load (T25), flight configuration (T30).
