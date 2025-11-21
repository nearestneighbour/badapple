*What*

Trying to show Bad Apple music video on this ESP32 chip I got.

Bad Apple music video: https://www.youtube.com/watch?v=FtutLA63Cp8

I got the extracted frames from: https://github.com/trung-kieen/bad-apple-ascii/tree/main/frames-bad-apple

*How*

Edit generate_hpp.py to have the right settings, generate a HPP file, edit OLED.hpp if necessary, use Arduino IDE to upload binaries.

*To do*

* Figure out other compression algorithms. Currently the best approach (RLE across frames using 7-bit integers) yields a data size of 1301727 bytes - down from 4246336 bytes for the uncompressed data.
