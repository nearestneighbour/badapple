#include "OLED.hpp"

#include "badapple_data.hpp"

Adafruit_SSD1306 display(OLED_SW, OLED_SH, &Wire, -1);
int frame = 0;

void draw_frame() {
    for (int i=0; i<688; i++) {
        for (byte j=0; j<8; j++) {
            int x = (8*i+j) % BA_FRMW;
            int y = (8*i+j) / BA_FRMW;
            if (BA_DATA[frame][i] & 1 << (7-j))
                display.drawPixel(x+BA_OFFX, y+BA_OFFY, SSD1306_WHITE);
        }
    }
}

void setup() {
    Serial.begin(115200);
    Wire.setPins(OLED_SDA, OLED_SCL);
    delay(10);

    if (!display.begin(SSD1306_SWITCHCAPVCC, OLED_ADDR)) {
        Serial.println(F("SSD1306 allocation failed"));
        for(;;) delay(5000);
    }

    display.cp437(true);
}

void loop() {
    display.clearDisplay(); // fillScreen() ?

    draw_frame();
    frame++;

    display.display();
    delay(OLED_FRAME);
}
