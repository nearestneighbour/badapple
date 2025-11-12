#ifndef BADAPPLE_HPP
#define BADAPPLE_HPP

#include "OLED.hpp"
#include "badapple_data_3_RLE_Frame.hpp"

void draw_frame(Adafruit_SSD1306& dsp, int fr) {
	bool col = BA_DATA[fr][0];
	short int tot = 0, ix = 1, x = 0;
	while (tot < BA_FRMW*BA_FRMH) {
		tot += BA_DATA[fr][ix];
		if (col) {
			for (int i=0; i<BA_DATA[fr][ix]; i++) {
				dsp.drawPixel((x % BA_FRMW) + BA_OFFX, (x / BA_FRMW) + BA_OFFY, SSD1306_WHITE);
				x++;
			}
		} else {
			x += BA_DATA[fr][ix];
		}

		ix++;
		col = !col;
	}
}

#endif
