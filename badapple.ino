#include "OLED.hpp"

//#include "badapple_1_RAW.hpp"
//#include "badapple_2_RLE.hpp"
#include "badapple_3_RLE_Frame.hpp"

Adafruit_SSD1306 display(OLED_SW, OLED_SH, &Wire, -1);
int frame = 0;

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

    draw_frame(display, frame++ % BA_NFRS); // wrong

    display.display();
    delay(OLED_FRAME);
}
