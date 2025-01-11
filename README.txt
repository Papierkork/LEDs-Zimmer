PWM Dimming LEDs generalized


Dependencies:
adafruit PCA9685 library
circuitpython with blinka
flask
neopixel

Configure by editing config.csv
form: 
group,mode,count,
a,x,y
a,x,y
...

with:   a ... number of LED group (0-3 (30.09.23))
        x ... either SK6812 or PCA9685
        y ... is count of LEDs in case of adressable LEDs

Config:
Disable Audio output from RPi when using i2c LED strips
https://blog.h7d.de/2017/11/22/led-streifen-mit-sk6812-fuer-hintergrundbeleuchtung/

Add flaskLEDwebserver.service in /etc/systemd/system/ and activate with
sudo sysctl enable flaskLEDwebserver.service

start with sudo sysctl start flaskLEDwebserver.service
check with sysctl status flaskLEDwebserver.service
