#pragma once
// Host-only command/state test doubles. They do not simulate servo mechanics.
#include <cstdint>
#include <deque>
#include <sstream>
#include <string>

#define F(x) x
constexpr int LOW = 0, HIGH = 1, OUTPUT = 1, LED_BUILTIN = 13;
inline unsigned long fakeMillis = 0;
inline int pinLevels[64] = {};
inline void pinMode(int, int) {}
inline void digitalWrite(int pin, int value) { pinLevels[pin] = value; }
inline void noInterrupts() {}
inline void interrupts() {}
inline unsigned long millis() { return fakeMillis; }

struct MockSerial {
  std::deque<char> input;
  std::ostringstream output;
  void begin(unsigned long) {}
  int available() { return (int)input.size(); }
  int read() { char c=input.front(); input.pop_front(); return c; }
  template<class T> void print(T value) { output << value; }
  template<class T> void println(T value) { output << value << '\n'; }
};
inline MockSerial Serial;

struct Servo {
  bool enabled = false;
  int pulse = 1500;
  int pulseAtAttach = -1;
  uint8_t attach(int, int, int) { pulseAtAttach=pulse; enabled=true; return 0; }
  void detach() { enabled=false; }
  bool attached() { return enabled; }
  void writeMicroseconds(int value) { pulse=value; }
};
