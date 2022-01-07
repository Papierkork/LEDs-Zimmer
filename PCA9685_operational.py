import curses
import board
import busio
import adafruit_pca9685
from flask import Flask, render_template, request, redirect, url_for
import threading
import logging
import time

log = logging.getLogger('werkzeug')
log.disabled = 1



i2c = busio.I2C(board.SCL, board.SDA)
pca = adafruit_pca9685.PCA9685(i2c)

ListLEDs = [
    (pca, [0, 1, 2, 3]),
    (pca, [4, 5, 6, 7]),
    (pca, [8, 9, 10, 11]),
    (pca, [12, 13, 14, 15])
]


ListLedValues = []

for i in range (len(ListLEDs)):
    ListLedValues.append([0, 0, 0, 0])

ListLedValues12Bit = []

for i in range(len(ListLEDs)):
    ListLedValues12Bit.append([0, 0, 0, 0])

pca.frequency = 1000

pca.channels[0].duty_cycle = 65535
time.sleep(2)



for i in range(len(ListLEDs)*4):

        pca.channels[i].duty_cycle = 0


def LEDSetFunc(r, g, b, w, gruppe):

    ListLedValues[gruppe][0] = r
    ListLedValues[gruppe][1] = g
    ListLedValues[gruppe][2] = b
    ListLedValues[gruppe][3] = w

    print(ListLedValues)

    for k in range(gruppe+1):
 #       for i in range(4):
         #   ListLedValues12Bit[k][i] = int(101*(1.015**(ListLedValues[k][i]))-20)

         #   if ListLedValues[k][i] == 0:
         #       ListLedValues12Bit[k][i] = 0

         #   print(ListLedValues12Bit)
        Group = ListLEDs[k]
        pca.channels[Group[1][0]].duty_cycle = ListLedValues[k][0]
        pca.channels[Group[1][1]].duty_cycle = ListLedValues[k][1]
        pca.channels[Group[1][2]].duty_cycle = ListLedValues[k][2]
        pca.channels[Group[1][3]].duty_cycle = ListLedValues[k][3]
        print(pca.channels[Group[1][0]].duty_cycle)
        print(pca.channels[Group[1][1]].duty_cycle)
        print(pca.channels[Group[1][2]].duty_cycle)
        print(pca.channels[Group[1][3]].duty_cycle)




app = Flask(__name__)


@app.route("/")

def hello_world():

    return render_template('slider.html')
    if KeyboardInterrupt() == 1:
        pca.reset()

@app.route("/", methods=["POST"] )


def query(  ):

   LEDSetFunc(int(request.form['rot']), int(request.form['gruen']), int(request.form['blau']), int(request.form['weiss']), int(request.form['Gruppe']))
   print(request.form)
   return redirect(url_for("hello_world"))


app.run(host='0.0.0.0')







