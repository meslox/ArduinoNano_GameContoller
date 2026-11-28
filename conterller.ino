const int UP_BUTTON    = 2;
const int DOWN_BUTTON  = 3;
const int LEFT_BUTTON  = 4;
const int RIGHT_BUTTON = 5;
const int ENTER_BUTTON = 6;

void setup() {
    pinMode(UP_BUTTON, INPUT_PULLUP);
    pinMode(DOWN_BUTTON, INPUT_PULLUP);
    pinMode(LEFT_BUTTON, INPUT_PULLUP);
    pinMode(RIGHT_BUTTON, INPUT_PULLUP);
    pinMode(ENTER_BUTTON, INPUT_PULLUP);

    // Start serial communication
    Serial.begin(9600);
}

void loop() {

    if (digitalRead(UP_BUTTON) == LOW) {
        Serial.write('U');
        delay(200);
    }

    if (digitalRead(DOWN_BUTTON) == LOW) {
        Serial.write('D');
        delay(200);
    }

    if (digitalRead(LEFT_BUTTON) == LOW) {
        Serial.write('L');
        delay(200);
    }

    if (digitalRead(RIGHT_BUTTON) == LOW) {
        Serial.write('R');
        delay(200);
    }

    if (digitalRead(ENTER_BUTTON) == LOW) {
        Serial.write('E');
        delay(200);
    }
}
