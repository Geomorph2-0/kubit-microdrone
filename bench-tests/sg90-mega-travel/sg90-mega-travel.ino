/*
 * One unloaded SG90, Arduino Mega 2560, signal D9.
 * Serial Monitor: 115200 baud, Newline (or Both NL & CR).
 * The Mega is temporary verification equipment, NOT the final fixture MCU.
 * Manual 500-2500 us travel tester. Commands are NOT measured angles.
 */
#include <Servo.h>
#include <ctype.h>
#include <errno.h>
#include <stdlib.h>
#include <string.h>

const uint8_t SIGNAL_PIN = 9;
const int CENTER_US = 1500;
// Ordinary exploration window, NOT guaranteed-safe SG90 endpoints.
const int GUARD_MIN_US = 500;
const int GUARD_MAX_US = 2500;
const unsigned long IDLE_OFF_MS = 60000UL;
const unsigned long RAMP_INTERVAL_MS = 20UL;
const int RAMP_STEP_US = 5;

Servo testServo;
int outputUs = CENTER_US;
int targetUs = CENTER_US;
int windowLowUs = 1000;
int windowHighUs = 2000;
unsigned long lastCommandMs = 0;
unsigned long lastRampMs = 0;
char lineBuffer[32];
uint8_t lineLength = 0;
bool discardLine = false;
bool wideMode = false;
void status() {
  Serial.print(testServo.attached() ? F("ON  ") : F("OFF "));
  Serial.print(F("command_us=")); Serial.print(outputUs);
  Serial.print(F(" target_us=")); Serial.print(targetUs);
  Serial.print(F(" allowed_us=")); Serial.print(windowLowUs);
  Serial.print('-'); Serial.println(windowHighUs);
  Serial.println(wideMode ? F("Mode: WIDE manual targets, ramp retained")
                          : F("Mode: incremental, max 100-us target change"));
  Serial.println(F("Physical angle: measure with the pointer/protractor."));
}

void outputOff() {
  // detach() alone can leave the pin high if interrupted during a pulse.
  noInterrupts();
  testServo.detach();
  digitalWrite(SIGNAL_PIN, LOW);
  interrupts();
  digitalWrite(LED_BUILTIN, LOW);
  targetUs = outputUs;
  wideMode = false;
  Serial.println(F("OFF: pulses stopped. This does NOT disconnect servo power."));
}

void help() {
  Serial.println(F("c       arm at 1500 us, or return to 1500 if already on"));
  Serial.println(F("+ / -   request +10 / -10 us; wait for AT COMMAND"));
  Serial.println(F("] / [   request +2 / -2 us for fine adjustment"));
  Serial.println(F("p 1400  request a pulse value (max 100-us change per command)"));
  Serial.println(F("wide    unlock 500-2500 us and larger manual targets; NO movement"));
  Serial.println(F("        ramp/STOP remain active; c after OFF resets this mode"));
  Serial.println(F("lo / hi expand one window edge by 25 us, only while at that edge"));
  Serial.println(F("s       status / keep output active for another 60 seconds"));
  Serial.println(F("!       stop pulses immediately when received; no newline needed"));
  Serial.println(F("h       help; automatic output-off after 60 seconds without a command"));
  Serial.println(F("Begin with +/-10 us near center. Never paste a sequence or seek a hard stop."));
}

bool readyToMove() {
  if (!testServo.attached()) {
    Serial.println(F("OFF. Send c deliberately to start at 1500 us."));
    return false;
  }
  if (outputUs != targetUs) {
    Serial.println(F("BUSY: wait for AT COMMAND, or send ! to stop."));
    return false;
  }
  return true;
}

void requestPulse(long value) {
  if (!readyToMove()) return;
  if (value < windowLowUs || value > windowHighUs) {
    Serial.println(F("REJECTED: outside current software window. Not a measured mechanical limit."));
    return;
  }
  if (!wideMode && labs(value - outputUs) > 100) {
    Serial.println(F("REJECTED: maximum 100-us change; use smaller steps and observe."));
    return;
  }
  targetUs = (int)value;
  lastRampMs = millis();
  Serial.print(F("TARGET command_us=")); Serial.println(targetUs);
}

void center() {
  if (!testServo.attached()) {
    windowLowUs = 1000;
    windowHighUs = 2000;
    wideMode = false;
    outputUs = targetUs = CENTER_US;
    // Set the stored pulse before re-enabling output, so no stale endpoint is sent.
    noInterrupts();
    testServo.writeMicroseconds(CENTER_US);
    testServo.attach(SIGNAL_PIN, GUARD_MIN_US, GUARD_MAX_US);
    testServo.writeMicroseconds(CENTER_US);
    interrupts();
    digitalWrite(LED_BUILTIN, HIGH);
    Serial.println(F("ON at 1500-us command. Initial physical movement may be abrupt."));
  } else {
    targetUs = CENTER_US;
    Serial.println(F("Returning gradually to the 1500-us reference."));
  }
  lastRampMs = millis();
  status();
}

void expandWindow(bool lower) {
  if (!readyToMove()) return;
  int edge = lower ? windowLowUs : windowHighUs;
  if (outputUs != edge) {
    Serial.println(F("REJECTED: expansion requires reaching that software edge first."));
    return;
  }
  int next = edge + (lower ? -25 : 25);
  if (next < GUARD_MIN_US || next > GUARD_MAX_US) {
    Serial.println(F("Measured test-window limit reached: 500-2500 us."));
    return;
  }
  if (lower) windowLowUs = next;
  else windowHighUs = next;
  Serial.println(F("Window expanded only; servo has NOT moved. Use tiny steps if motion is healthy."));
  status();
}

void enableWideMode() {
  if (!readyToMove()) return;
  if (outputUs < GUARD_MIN_US || outputUs > GUARD_MAX_US) {
    Serial.println(F("Return with c before resetting the wide window."));
    return;
  }
  wideMode = true;
  windowLowUs = GUARD_MIN_US;
  windowHighUs = GUARD_MAX_US;
  Serial.println(F("WIDE enabled; no movement. Manual targets 500-2500 us, gradual ramp."));
  Serial.println(F("Unknown travel: use small steps. Larger targets only across observed clear travel."));
  Serial.println(F("No angle feedback or stop detection. ! stops pulses; unplug if straining."));
  status();
}

void handleLine(char *line) {
  while (isspace((unsigned char)*line)) ++line;
  size_t n = strlen(line);
  while (n && isspace((unsigned char)line[n-1])) line[--n] = '\0';
  if (!n) return;
  lastCommandMs = millis();
  if (!strcmp(line, "c")) center();
  else if (!strcmp(line, "wide")) enableWideMode();
  else if (!strcmp(line, "+")) requestPulse((long)outputUs + 10);
  else if (!strcmp(line, "-")) requestPulse((long)outputUs - 10);
  else if (!strcmp(line, "]")) requestPulse((long)outputUs + 2);
  else if (!strcmp(line, "[")) requestPulse((long)outputUs - 2);
  else if (!strcmp(line, "lo")) expandWindow(true);
  else if (!strcmp(line, "hi")) expandWindow(false);
  else if (!strcmp(line, "s")) status();
  else if (!strcmp(line, "h")) help();
  else if (line[0] == 'p' && isspace((unsigned char)line[1])) {
    char *end;
    errno = 0;
    long value = strtol(line+2, &end, 10);
    if (errno == ERANGE || end == line+2 || *end != '\0')
      Serial.println(F("REJECTED: use p followed by one integer pulse width."));
    else requestPulse(value);
  } else Serial.println(F("Unknown command. Send h for help."));
}

void setup() {
  pinMode(SIGNAL_PIN, OUTPUT);
  digitalWrite(SIGNAL_PIN, LOW);
  pinMode(LED_BUILTIN, OUTPUT);
  digitalWrite(LED_BUILTIN, LOW);
  Serial.begin(115200);
  Serial.println(F("SG90 travel verification / Mega 2560 / one unloaded servo on D9"));
  Serial.println(F("Starts OFF. Manual commands only; 500-2500 us maximum window."));
  help();
}

void loop() {
  while (Serial.available()) {
    char ch = (char)Serial.read();
    if (ch == '!') {
      outputOff();
      lineLength = 0;
      discardLine = false;
      // Discard commands already queued behind STOP.
      while (Serial.available()) Serial.read();
      return;
    }
    if (ch == '\n' || ch == '\r') {
      if (!discardLine && lineLength) {
        lineBuffer[lineLength] = '\0';
        handleLine(lineBuffer);
      }
      lineLength = 0;
      discardLine = false;
    } else if (!discardLine) {
      if (lineLength < sizeof(lineBuffer)-1) lineBuffer[lineLength++] = ch;
      else {
        discardLine = true;
        lineLength = 0;
        Serial.println(F("REJECTED: input line too long."));
      }
    }
  }
  if (!testServo.attached()) return;
  unsigned long now = millis();
  if ((unsigned long)(now - lastCommandMs) >= IDLE_OFF_MS) {
    outputOff();
    Serial.println(F("60-second idle timeout. Send c to re-arm; window resets."));
    return;
  }
  if (outputUs != targetUs && (unsigned long)(now - lastRampMs) >= RAMP_INTERVAL_MS) {
    lastRampMs = now;
    int distance = targetUs-outputUs;
    outputUs += distance > 0 ? (distance > RAMP_STEP_US ? RAMP_STEP_US : distance)
                            : (distance < -RAMP_STEP_US ? -RAMP_STEP_US : distance);
    testServo.writeMicroseconds(outputUs);
    if (outputUs == targetUs) {
      Serial.print(F("AT COMMAND ")); Serial.print(outputUs);
      Serial.println(F(" us. Wait for physical settling, then read the protractor."));
    }
  }
}
