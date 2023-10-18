import curses
import board
import busio
import adafruit_pca9685
import neopixel
from flask import Flask, render_template, request, redirect, url_for
import threading
import time
import csv

# Configure by editing config.csv
# form: 
# group,mode,count,
# a,x,y
# a,x,y
# ...

# with:   a ... number of LED group (limited to 0-3 (30.09.23))
#         x ... either SK6812 or PCA9685
#         y ... is count of LEDs in case of adressable LEDs

# NeoPixels must be connected to D10, D12, D18 or D21 to work.
pixel_pin = board.D18
# The order of the pixel colors - RGB or GRB. Some NeoPixels have red and green reversed!
# For RGBW NeoPixels, simply change the ORDER to RGBW or GRBW.
ORDER = neopixel.GRBW
i2c = 0
pca = 0
pixels = 0
ListLEDs = []
groups = [] # list of lists with entries of form: [group_ID, LED_type, LED_count]
pixels = []
with open('config.csv') as config:
    csvreader = csv.reader(config)
    #print(csvreader)
    header_config = next(csvreader)
    #print(header_config)
    i = 0
    for row in csvreader:
        #print(F"recent row: {row}")
        if row[1] == 'SK6812':
            groups.append([row[1], int(row[2])])
            group = []
            for i in range(int(row[2])):
                group.append([0,0,0,0])
            ListLEDs.append(group)
            pixels.append(neopixel.NeoPixel(
                pixel_pin, int(row[2]), auto_write=False, pixel_order=ORDER
            ))

        if row[1] == 'PCA9685':
            groups.append([row[1], int(row[2])])
            ListLEDs.append([[0,0,0,0]])         
            i2c = busio.I2C(board.SCL, board.SDA)
            pca = adafruit_pca9685.PCA9685(i2c)
            pca.frequency = 1000
            for i in range(len(pca.channels)):
                pca.channels[i*4].duty_cycle = 65535
            time.sleep(2)
            
            for i in range(len(pca.channels)):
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

        for k in range(gruppe+1):
            Group = ListLEDs[k]
            pca.channels[Group[1][0]].duty_cycle = ListLedValues[k][0]
            pca.channels[Group[1][1]].duty_cycle = ListLedValues[k][1]
            pca.channels[Group[1][2]].duty_cycle = ListLedValues[k][2]
            pca.channels[Group[1][3]].duty_cycle = ListLedValues[k][3]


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
    LEDStoreFunc(int(request.form['rot']), int(request.form['gruen']), int(request.form['blau']),\
            int(request.form['weiss']), int(request.form['Speicherplatz']))
    LEDSetFunc(int(request.form['rot']), int(request.form['gruen']), int(request.form['blau']),\
            int(request.form['weiss']), int(request.form['Gruppe']), int(request.form['Speicheraufruf']))
    return redirect(url_for("hello_world"))

app.run(host='0.0.0.0')







