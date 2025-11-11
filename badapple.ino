#include "OLED.hpp"

#include "badapple_data.hpp"

Adafruit_SSD1306 display(OLED_SW, OLED_SH, &Wire, -1);
int frame = 0;

void draw_frame_raw(int fr) {
    for (int i=0; i<BA_NFRS; i++) {
        for (byte j=0; j<8; j++) {
            int x = (8*i+j) % BA_FRMW;
            int y = (8*i+j) / BA_FRMW;
            if (BA_DATA[fr][i] & 1 << (7-j))
                display.drawPixel(x+BA_OFFX, y+BA_OFFY, SSD1306_WHITE);
        }
    }
}

void draw_frame_rle(int fr) {
    int ix = 0;
    for (int y=0; y<BA_FRMH; y++) {
        byte tot = 0, x = 0;
        bool col = BA_DATA[fr][ix++] > 0;
        while (tot < BA_FRMW) {
            byte npx = BA_DATA[fr][ix++];
            tot += npx;

            if (col) {
                for (int i=0; i<npx; i++) {
                    display.drawPixel(x+++BA_OFFX, y+BA_OFFY, SSD1306_WHITE);
                }
            } else {
                x += npx;
            }

            col = !col;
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

    draw_frame_rle(frame++);

    display.display();
    delay(OLED_FRAME);
}
