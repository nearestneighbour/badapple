#include "OLED.hpp"

//#include "badapple_data_1_RAW.hpp"
//#include "badapple_data_2_RLE.hpp"
//#include "badapple_data_3_RLE_Frame.hpp"
#include "badapple_data_4_RLE_Full.hpp"

//#include "badapple_1_RAW.hpp"
//#include "badapple_2_RLE.hpp"
//#include "badapple_3_RLE_Frame.hpp"
#include "badapple_4_RLE_Full.hpp"

Adafruit_SSD1306 display(OLED_SW, OLED_SH, &Wire, -1);
Badapple_RLE_Full ba(display);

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

    ba.draw_frame(); // wrong

    display.display();
    delay(OLED_FRAME);
}
