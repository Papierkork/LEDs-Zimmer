import wiringpi as piwiring # the name seems backwards IMO
import time

pin=12
piwiring.wiringPiSetupGpio()

  #hardware pwm
piwiring.pinMode(pin, 2)

try:

    while True:

        for i in range (0, 1025, 1):
            piwiring.pwmWrite(pin, i) # 50%
            print(i)
            time.sleep(0.0048)

        for i in range (1024, -1, -1):
            piwiring.pwmWrite(pin, i)
            print(i)
            time.sleep(0.0048)
        # software pwm
        # piwiring.pinMode(pin, 1)
        # piwiring.softPwmCreate(pin,0,100)
        # piwiring.softPwmWrite(pin, 50) # 50%
        # time.sleep(3)
        # piwiring.softPwmWrite(pin, 0) # 0%
except KeyboardInterrupt:
    piwiring.pinMode(pin, 0)
    print("Done")
