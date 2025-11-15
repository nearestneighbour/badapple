#ifndef BADAPPLE_RLE_HPP
#define BADAPPLE_RLE_HPP

#include "badapple.hpp"

class Badapple_RLE : public Badapple {
public:
    void draw_frame() {
        int ix = 0;
        for (int y=0; y<BA_FRMH; y++) {
            byte tot = 0, x = 0;
            bool col = BA_DATA[frame][ix++] > 0;
            while (tot < BA_FRMW) {
                byte npx = BA_DATA[frame][ix++];
                tot += npx;

                if (col) {
                    for (int i=0; i<npx; i++) {
                        disp.drawPixel(x+++BA_OFFX, y+BA_OFFY, SSD1306_WHITE);
                    }
                } else {
                    x += npx;
                }

                col = !col;
            }
        }

        frame++;
    }
};

#endif
