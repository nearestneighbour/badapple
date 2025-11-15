*What*

Trying to show Bad Apple music video on this ESP32 chip I got.

Bad Apple music video: https://www.youtube.com/watch?v=FtutLA63Cp8

I got the extracted frames from: https://github.com/trung-kieen/bad-apple-ascii/tree/main/frames-bad-apple

*How*

Edit generate_hpp.py to have the right settings, generate a HPP file, edit OLED.hpp if necessary, use Arduino IDE to upload binaries.

*To do*

* In Badapple_RLE_Full, figure out method to store data in short ints when only 2-3 data points are larger than 2^16.

* Figure out other compression algorithms
