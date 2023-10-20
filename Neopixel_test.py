import board
import busio
import neopixel
import time
# NeoPixels must be connected to D10, D12, D18 or D21 to work.
pixel_pin = board.D21
# The order of the pixel colors - RGB or GRB. Some NeoPixels have red and green reversed!
# For RGBW NeoPixels, simply change the ORDER to RGBW or GRBW.
ORDER = neopixel.GRBW

pixels = neopixel.NeoPixel(pixel_pin, 330, bpp=4, pixel_order=ORDER, auto_write=False)
while(True):
    for i in range(255):
        time.sleep(0.01)
        pixels.fill((i,i,i,i))
    #pixels[15] = (0,244,0,0)
    #pixels[12] = (0,244,0,0)
    #pixels[9]= (0,244,0,0)
        pixels.show()
    #print(F"Started Pixels")
    #pixels.fill((0,255,0,0))
    #pixels[15] = (0,0,0,0)
    #pixels[15] = (100,0,0,100)
    for i in range(255):
        pixels.fill((255-i,255-i,255-i,255-i))
        pixels.show()
        time.sleep(0.01)
