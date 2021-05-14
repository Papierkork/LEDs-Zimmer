
import board
import busio
import adafruit_pca9685
i2c = busio.I2C(board.SCL, board.SDA)
pca = adafruit_pca9685.PCA9685(i2c)


pca.frequency = 1000

led_channel1 = pca.channels[0]
led_channel2 = pca.channels[8]
led_channel2.duty_cycle = 0xffff
try:
    while True:

        for i in range(0, 0xffff, 5):
            led_channel1.duty_cycle = i

except KeyboardInterrupt:
    led_channel1.duty_cycle = 0
    print("Done")



