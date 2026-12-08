void loop() {
  if (Serial.available() > 0) {
    char command = Serial.read();

    digitalWrite(PIN_ALL, LOW); // Reseta LEDs

    switch (command) {
      case 'U': digitalWrite(PIN_UP, HIGH); break;
      case 'D': digitalWrite(PIN_DOWN, HIGH); break;
      case 'L': digitalWrite(PIN_LEFT, HIGH); break;
      case 'R': digitalWrite(PIN_RIGHT, HIGH); break;
    }
  }
}
