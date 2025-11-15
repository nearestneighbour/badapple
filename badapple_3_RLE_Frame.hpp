#ifndef BADAPPLE_RLE_FRAME_HPP
#define BADAPPLE_RLE_FRAME_HPP

#include "badapple.hpp"

class Badapple_RLE_Frame : public Badapple {
public:
	void draw_frame() {
		bool col = BA_DATA[frame][0];
		short int tot = 0, ix = 1, x = 0;
		while (tot < BA_FRMW*BA_FRMH) {
			tot += BA_DATA[frame][ix];
			if (col) {
				for (int i=0; i<BA_DATA[frame][ix]; i++) {
					disp.drawPixel((x % BA_FRMW) + BA_OFFX, (x / BA_FRMW) + BA_OFFY, SSD1306_WHITE);
					x++;
				}
			} else {
				x += BA_DATA[frame][ix];
			}

			ix++;
			col = !col;
		}

		frame++;
	}
};

#endif
