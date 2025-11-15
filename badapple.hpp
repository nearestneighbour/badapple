#ifndef BADAPPLE_HPP
#define BADAPPLE_HPP

#include "OLED.hpp"

class Badapple {
protected:
    Adafruit_SSD1306& disp;
    int frame = 0;

public:
    Badapple(Adafruit_SSD1306& disp) : disp(disp) {}
    int next() { return (++frame == BA_NFRS ? frame = 0 : frame); }

    virtual void draw_frame() = 0;
};

#endif
