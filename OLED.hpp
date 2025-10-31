#ifndef OLED_HPP
#define OLED_HPP

#include <SPI.h>
#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

#define OLED_SW      128        // Screen width
#define OLED_SH      64         // Screen height
#define OLED_SDA     5          // GPIO pin used for SDA
#define OLED_SCL     4          // GPIO pin used for SCL
#define OLED_ADDR    0x3C       // Memory address for OLED screen
#define OLED_FRAME   500         // Frame duration

#endif
