import board
import busio
import adafruit_pca9685
import time

i2c = busio.I2C(board.SCL, board.SDA)
pca = adafruit_pca9685.PCA9685(i2c)


pca.frequency = 200

pca.channels[0].duty_cycle = 4096


print(pca.channels[0].duty_cycle)

time.sleep(2)
pca.channels[0].duty_cycle = 65535

time.sleep(2)

pca.channels[0].duty_cycle = 0



print('done')
