import curses
import board
import busio
import adafruit_pca9685
from flask import Flask, render_template, request, redirect, url_for
import threading
import logging
import time
import csv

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


Speicherplaetze = []


with open('LED_Vals.csv') as file:

    csvreader = csv.reader(file)
    header_Speicherplaetze = next(csvreader)
    for row in csvreader:
        Speicherplaetze.append(row)

for i in range (len(Speicherplaetze)):
    for k in range (len(Speicherplaetze[1])):
        Speicherplaetze[i][k] = int(Speicherplaetze[i][k])

print(Speicherplaetze)


def LEDSetFunc(r, g, b, w, gruppe, speicheraufruf):

    if(gruppe == 1000):

        return()
    else:

        if(speicheraufruf == 1000):

            ListLedValues[gruppe][0] = r
            ListLedValues[gruppe][1] = g
            ListLedValues[gruppe][2] = b
            ListLedValues[gruppe][3] = w

        else:

            ListLedValues[gruppe][0] = Speicherplaetze[speicheraufruf][0]
            ListLedValues[gruppe][1] = Speicherplaetze[speicheraufruf][1]
            ListLedValues[gruppe][2] = Speicherplaetze[speicheraufruf][2]
            ListLedValues[gruppe][3] = Speicherplaetze[speicheraufruf][3]



        print("LEDValues:", ListLedValues)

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

def LEDStoreFunc(r, g, b, w, speicherplatz):

    if(speicherplatz == 1000):

        return()

    else:
        Speicherplaetze[speicherplatz][0] = r
        Speicherplaetze[speicherplatz][1] = g
        Speicherplaetze[speicherplatz][2] = b
        Speicherplaetze[speicherplatz][3] = w

        with open('LED_Vals.csv', 'w') as file:

            csvwriter = csv.writer(file)
            csvwriter.writerow(header_Speicherplaetze)
            csvwriter.writerows(Speicherplaetze)

        print("Speicherplaetze:", Speicherplaetze )



app = Flask(__name__)


@app.route("/")

def hello_world():

    return render_template('slider.html')
    if KeyboardInterrupt() == 1:
        pca.reset()

@app.route("/", methods=["POST"] )


def query(  ):
#   print("Speicherplatz:". int(request.form['Speicherplatz']))
 #  if(int(request.form['Speicherplatz']) == 0 or 1 or 2 or 3):
        LEDStoreFunc(int(request.form['rot']), int(request.form['gruen']), int(request.form['blau']), int(request.form['weiss']), int(request.form['Speicherplatz']))
       # print("Speichern ausgelöst")

#   if(int(request.form['Gruppe']) == 0 or 1 or 2 or 3):
        LEDSetFunc(int(request.form['rot']), int(request.form['gruen']), int(request.form['blau']), int(request.form['weiss']), int(request.form['Gruppe']), int(request.form['Speicheraufruf']))
       # print("direkt Schreiben ausgelöst")

#   elif(int(request.form[Gruppe]) == 1000):
        return redirect(url_for("hello_world"))


 #  return redirect(url_for("hello_world"))




#  print(request.form)
 # return redirect(url_for("hello_world"))


app.run(host='0.0.0.0')







