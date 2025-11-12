#ifndef BADAPPLE_HPP
#define BADAPPLE_HPP

#include "OLED.hpp"
#include "badapple_data_2_RLE.hpp"

void draw_frame(Adafruit_SSD1306& dsp, int fr) {
    int ix = 0;
    for (int y=0; y<BA_FRMH; y++) {
        byte tot = 0, x = 0;
        bool col = BA_DATA[fr][ix++] > 0;
        while (tot < BA_FRMW) {
            byte npx = BA_DATA[fr][ix++];
            tot += npx;

            if (col) {
                for (int i=0; i<npx; i++) {
                    dsp.drawPixel(x+++BA_OFFX, y+BA_OFFY, SSD1306_WHITE);
                }
            } else {
                x += npx;
            }

            col = !col;
        }
    }
}

#endif
