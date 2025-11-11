*What*

Trying to show Bad Apple music video on this ESP32 chip I got.

Bad Apple music video: https://www.youtube.com/watch?v=FtutLA63Cp8

I got the extracted frames from: https://github.com/trung-kieen/bad-apple-ascii/tree/main/frames-bad-apple

*How*

Edit generate_hpp.py to have the right settings, generate badapple_data.hpp, edit OLED.hpp accordingly, use Arduino IDE to upload to the chip.

*To do*

* Compare RLE in space vs time

* Implement frame-wise RLE instead of row-wise RLE

* Organize encoding strategies into separate C++ classes

* Figure out other compression algorithms
