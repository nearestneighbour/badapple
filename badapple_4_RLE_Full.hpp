#ifndef BADAPPLE_RLE_FULL_HPP
#define BADAPPLE_RLE_FULL_HPP

#include "badapple.hpp"

class Badapple_RLE_Full : public Badapple {
	const int NUMPX = BA_FRMW*BA_FRMH;
	int ix = 1, rest = 0;
	bool col;

public:
	Badapple_RLE_Full(Adafruit_SSD1306& disp) : Badapple(disp), col(BA_DATA[0]) {}

	void draw_frame() {
		int x = 0, px;
		while (x < NUMPX) {
			if (rest > 0) {
				px = rest;
				rest = 0;
			} else {
				px = BA_DATA[ix];
			}

			if (x + px > NUMPX) {
				int diff = x + px - NUMPX;
				rest = diff;
				px -= diff;
			}

			if (col) {
				for (int i=0; i<px; i++) {
					disp.drawPixel((x % BA_FRMW) + BA_OFFX, (x / BA_FRMW) + BA_OFFY, SSD1306_WHITE);
					x++;
				}
			} else {
				x += px;
			}

			if (rest == 0) {
				ix++;
				col = !col;
			}
		}

		next();
	}

	int next() {
		Badapple::next();
		if (frame == 0) {
			ix = 1, rest = 0, col = BA_DATA[0];
		}
		return frame;
	}
};

#endif
