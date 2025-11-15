#ifndef BADAPPLE_RAW_HPP
#define BADAPPLE_RAW_HPP

#include "badapple.hpp"

class Badapple_RAW : public Badapple {
public:
    void draw_frame() {
        for (int i=0; i<BA_NFRS; i++) {
            for (byte j=0; j<8; j++) {
                int x = (8*i+j) % BA_FRMW;
                int y = (8*i+j) / BA_FRMW;
                if (BA_DATA[frame][i] & 1 << (7-j))
                    disp.drawPixel(x+BA_OFFX, y+BA_OFFY, SSD1306_WHITE);
            }
        }

        frame++;
    }
};

#endif
