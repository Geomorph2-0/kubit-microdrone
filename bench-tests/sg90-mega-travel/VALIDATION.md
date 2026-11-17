# Verification record — restored manual tester

Date: 2026-11-06. Extended-range experiments cancelled at the user's request.
The custom Timer3 driver, automatic sweeps, extrapolated profiles, free mode and
endpoint probes were removed. The standard Arduino Servo library is restored.

- Arduino CLI 1.5.1; AVR core 1.8.7; Servo library 1.3.0.
- Mega 2560 compilation passed: 9,036 bytes flash and 417 bytes RAM.
- Four unused-parameter warnings came from Arduino core `new.cpp`; none from
  the sketch.
- Host tests passed with `g++ -std=c++17 -Wall -Wextra -Werror`: detached startup,
  reference before re-attachment, gradual ramp, busy rejection, manual window
  limits, malformed input, immediate stop, queue discard and idle timeout.
- Tests explicitly reject removed `sweep`, `free`, `probe` commands and pulse
  requests below 500 or above 2500 us. `wide` remains manual and bounded.

Reproduce from the project root:

```bash
g++ -std=c++17 -Wall -Wextra -Werror \
  -I bench-tests/sg90-mega-travel/tests/mocks \
  bench-tests/sg90-mega-travel/tests/console_test.cpp \
  -o /tmp/microdrone-sg90-console-test
/tmp/microdrone-sg90-console-test
```

These checks did not upload firmware or operate the servo. The user reported
approximately 180° between 500 and 2500 us and minimal extra movement beyond;
that is the accepted design basis. Loaded precision and each unit's pulse map
remain physical measurements. Host mocks do not validate AVR timing or mechanics.
