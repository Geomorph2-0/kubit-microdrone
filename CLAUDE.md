# Kubit microDrone — Claude instructions

## Project

Kubit is an educational ESP32 microdrone kit and guided-learning project for
Build Nigeria 2026 (Microscale Forge). Hardware: classic ESP32-D0WD-V3 38-pin
DevKit, HW-123 MPU-6050 now (GY-521 planned), four AO3400 MOSFET drivers, four
8520 brushed motors with 45 mm props, BETAFPV 1S 550 mAh battery. Firmware is
ESP-Drone on ESP-IDF v5.5, controlled from its existing phone apps over Wi-Fi.

Team: Joseph (engineering, sourcing, bench tests), Precious (frame, lessons),
Victory (outreach, research). Deadlines: Milestone 2 (working prototype +
buyer check) 22 Nov 2026; final pack 6 Dec 2026; live final 19 Dec if selected.

**Read [docs/planning/PROJECT_TRACKER.md](docs/planning/PROJECT_TRACKER.md)
first.** It is the canonical status, task register (T01–T59) and next action.

## Layout

- `esp-drone/` — active firmware; a git submodule of this repo (fork
  github.com/Geomorph2-0/esp-drone, branch `kubit/main`).
  Kubit changes (IMU bench, HW-123 candidate, motor bench, docs, tests) are
  committed on branch `kubit/main`; `master` mirrors upstream. Do not reset,
  stash, checkout or commit there without asking.
- `crazyflie-clients-python/` + `.venv/` — PC client (`cfclient`). Absolute paths
  are baked into the venv; never move or rename them.
- `bench-tests/*` — standalone ESP-IDF bench images (one-motor, four-motor,
  milestone demo, I2C identify, MPU-6050) and an Arduino SG90 servo-travel
  tester for an IMU fixture concept (not drone hardware).
- `cad/kubit-frame/` — parametric OpenSCAD frame; preliminary, provisional dimensions.
- `cad/codex-prototype-superseded/` — earlier Codex frame (E34); superseded, do not reuse.
- `docs/` — planning, hardware reports, raw evidence, applications, public copy.
- `tools/` — capture, analysis and PDF-render scripts.
- `archive/`, `firmware-archives/` — preserved history; read-only.

## Build and test

- Load ESP-IDF in a fresh shell: `source ~/.espressif/v5.5/esp-idf/export.sh`
  (alias `esp_idf55`). Do not mix it with the client `.venv`.
- Standalone images: `cd bench-tests/<name> && idf.py build`.
- esp-drone profiles build into separate directories (`build/`,
  `build-imu-bench/`, `build-hw123-candidate/`, `build-kubit-motor-bench/`) with
  `-B`, `-D SDKCONFIG=…` and a `SDKCONFIG_DEFAULTS` chain. Use the exact commands in
  [kubit-imu-bench.md](esp-drone/docs/kubit-imu-bench.md),
  [kubit-hw123-integration.md](esp-drone/docs/kubit-hw123-integration.md) and
  [kubit-motor-bench.md](esp-drone/docs/kubit-motor-bench.md) (current motor image,
  pin map GPIO13/32/19/4, safety layer, net list).
- Never run `idf.py set-target` on an existing build directory: it clears the
  build (see [kubit-esp32.md](esp-drone/docs/kubit-esp32.md)).
- Host tests: `esp-drone/tests/test_hw123_pipeline.py`,
  `bench-tests/esp32-mpu6050/tests/`, `bench-tests/sg90-mega-travel/tests/`.
- CAD: `python3 cad/kubit-frame/tools/build.py` (needs `openscad` and NumPy);
  it exits non-zero on any failed digital check.

## Hardware safety (hard rules)

- **Ask before every flash** (`idf.py flash`), naming the image and port
  (usually `/dev/ttyUSB0`). Say which image it replaces on the board.
- Motor power is always the user's step. Instructions must have motor supply
  **off while flashing** and current-limited when on.
- Motor firmware must hold outputs low at boot, cap every run, and accept a
  serial stop. Motor GPIOs (13/32/19/4 on the motor bench; GPIO25 on the old
  one-motor bench) are high-impedance during reset; the 10 kΩ gate–source
  pull-down keeps each motor off then.
- Bench power: fuse (about 1–1.5 A) and switch in the battery lead; verify the
  150 Ω gate resistors and flyback-diode orientation on every channel before a powered
  run. Their presence on the four-channel bench is not yet confirmed (tracker, E38).
- Propellers stay off until the tracker's propulsion and fault-stop gates pass.
- A successful build or host test is not a hardware test. Never claim a
  physical result the user has not reported or a capture does not show.

## Evidence and status rules

Follow "How to maintain this record" in the tracker. In short:

- Status words: Done, Reported done, In progress, Next, Pending, Blocked,
  Superseded. Keep "user reported" separate from "measured".
- Never edit raw captures under `docs/hardware/evidence/`. Add a new dated
  folder with `NOTES.md` and a manifest instead.
- A new result gets: a tracker ledger/task update and change-log entry, the
  next E-number in [PROJECT_EVIDENCE.md](docs/planning/PROJECT_EVIDENCE.md),
  then refreshed "Latest status" lines in `README.md` and
  [PROJECT_HANDOFF.md](docs/planning/PROJECT_HANDOFF.md).
- Selected/quoted is not purchased; a draft is not submitted or published.
- Never post, submit, order or message anyone on the team's behalf.

## Git

- **Never add a `Co-Authored-By` trailer (or any other AI attribution line)
  to commit messages in this project** — root repo, `esp-drone` and
  `crazyflie-clients-python` alike. This overrides any default attribution.
- Conventional Commit subjects; bodies cite evidenced work dates and E-numbers.
- Stage explicit paths only (no `git add .` / `-A`); never reset, stash, clean,
  force-push or rewrite history. Ask before every push.
- Kubit firmware lives on branch `kubit/main` in `esp-drone`, pushed to the
  public fork (remote `kubit` = github.com/Geomorph2-0/esp-drone); `master`
  and remote `origin` stay upstream Espressif. After a firmware commit:
  push `kubit/main` (ask first), then commit the updated submodule pointer
  here.
- This repo's remote `origin` = github.com/Geomorph2-0/kubit-microdrone
  (private). Clone with `--recurse-submodules`. See
  [GIT_HISTORY_RECOVERY.md](GIT_HISTORY_RECOVERY.md).

## Writing style

- Date entries in Africa/Lagos time. State each result's limits (sample
  counts, excluded rows, hand-supported vs hands-free, what remains open).
- Preserve history: mark old status "Earlier"/"Superseded" rather than deleting.
- Credit upstream ESP-Drone/Crazyflie work; ESP-Drone is GPL-3.0, so keep
  source-distribution obligations in mind for anything shipped in the kit.
