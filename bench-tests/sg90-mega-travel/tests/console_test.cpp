#include <cassert>
#include <iostream>
#include <string>
#include "../sg90-mega-travel.ino"

void send(const std::string &text) {
  for(char c: text+"\n") Serial.input.push_back(c);
  loop();
}
void finishRamp() {
  int iterations=0;
  while(outputUs!=targetUs) {
    int previous=outputUs;
    fakeMillis+=20;
    loop();
    assert(abs(outputUs-previous)<=RAMP_STEP_US);
    assert(++iterations<2000);
  }
}
void go(int pulse) {
  while(outputUs!=pulse) {
    int delta=pulse-outputUs;
    if(delta>100) delta=100;
    if(delta<-100) delta=-100;
    send("p "+std::to_string(outputUs+delta));
    finishRamp();
  }
}

int main() {
  setup();
  assert(!testServo.attached() && pinLevels[9]==LOW);
  send("wide"); assert(!wideMode && !testServo.attached());
  send("+"); assert(!testServo.attached());
  send("c"); assert(testServo.attached() && outputUs==1500);
  assert(testServo.pulseAtAttach==1500 && pinLevels[LED_BUILTIN]==HIGH);
  send("+"); assert(targetUs==1510 && outputUs==1500);
  send("-"); assert(targetUs==1510); // moving requests cannot queue
  finishRamp(); assert(outputUs==1510);
  send("["); finishRamp(); assert(outputUs==1508);
  send("p 2000"); assert(targetUs==1508); // oversized jump
  send("p 1500oops"); assert(targetUs==1508);
  send("p 999999999999999999999999"); assert(targetUs==1508);
  send("lo"); assert(windowLowUs==1000); // only at software boundary
  send("p 1600"+std::string(45,' ')); assert(targetUs==1508); // reject entire long line
  send("c"); finishRamp(); assert(outputUs==1500);
  go(1000);
  send("-"); assert(targetUs==1000); // window boundary enforced
  send("lo"); assert(windowLowUs==975 && outputUs==1000 && targetUs==1000);
  go(975);
  while(windowLowUs>500) { send("lo"); go(windowLowUs); }
  send("lo"); assert(windowLowUs==500 && outputUs==500);
  send("c"); finishRamp();
  go(2000);
  while(windowHighUs<2500) { send("hi"); go(windowHighUs); }
  send("hi"); assert(windowHighUs==2500 && outputUs==2500);
  send("!c"); // buffered re-arm behind STOP is discarded
  assert(!testServo.attached() && pinLevels[9]==LOW);
  send("c");
  assert(testServo.pulseAtAttach==1500 && outputUs==1500);
  assert(windowLowUs==1000 && windowHighUs==2000);
  send("p 1600"); fakeMillis+=20; loop();
  send("wide"); assert(!wideMode); // no mode changes mid-ramp
  send("!"); assert(!testServo.attached() && targetUs==outputUs);
  send("c");
  send("wide");
  assert(wideMode && windowLowUs==500 && windowHighUs==2500);
  assert(outputUs==1500 && targetUs==1500); // enabling mode cannot move
  send("p 499"); assert(targetUs==1500);
  send("p 2501"); assert(targetUs==1500);
  send("p 500"); assert(targetUs==500 && outputUs==1500);
  finishRamp(); assert(outputUs==500);
  send("p 2500"); finishRamp(); assert(outputUs==2500);
  send("p 500"); fakeMillis+=20; loop();
  send("!"); assert(!wideMode && !testServo.attached() && targetUs==outputUs);
  send("c");
  assert(!wideMode && windowLowUs==1000 && windowHighUs==2000);
  fakeMillis+=59999; loop(); assert(testServo.attached());
  send("s"); fakeMillis+=59999; loop(); assert(testServo.attached());
  fakeMillis+=1; loop(); assert(!testServo.attached() && pinLevels[LED_BUILTIN]==LOW);
  send("sweep 360"); assert(!testServo.attached());
  send("free"); assert(!testServo.attached());
  send("c"); send("wide");
  send("probe hi"); assert(windowHighUs==2500);
  send("p 2550"); assert(targetUs==1500);
  send("p 4500"); assert(targetUs==1500);
  send("p 490"); assert(targetUs==1500);
  std::cout << "PASS: manual tester, range limits, stop, timeout; removed commands rejected.\n";
}
