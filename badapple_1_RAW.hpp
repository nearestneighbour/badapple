#ifndef BADAPPLE_HPP
#define BADAPPLE_HPP

#include "badapple_data_1_RAW.hpp"

void draw_frame(Adafruit_SSD1306& dsp, int fr) {
    for (int i=0; i<BA_NFRS; i++) {
        for (byte j=0; j<8; j++) {
            int x = (8*i+j) % BA_FRMW;
            int y = (8*i+j) / BA_FRMW;
            if (BA_DATA[fr][i] & 1 << (7-j))
                dsp.drawPixel(x+BA_OFFX, y+BA_OFFY, SSD1306_WHITE);
        }
    }
}

#endif
