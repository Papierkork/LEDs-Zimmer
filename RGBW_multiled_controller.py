import curses
import board
import busio
import adafruit_pca9685
import neopixel
from flask import Flask, render_template, request, redirect, url_for
import threading
import time
import csv
import numpy as np
import RPi.GPIO as GPIO

BUTTON_GPIO = 17
GPIO.setmode(GPIO.BCM)
GPIO.setup(BUTTON_GPIO, GPIO.IN, pull_up_down=GPIO.PUD_UP)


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
pixel_pin = board.D21
# The order of the pixel colors - RGB or GRB. Some NeoPixels have red and green reversed!
# For RGBW NeoPixels, simply change the ORDER to RGBW or GRBW.
ORDER = neopixel.GRBW
pixel_count = 0
i2c = 0
pca = 0
pixels = 0
ListLEDs = []
groups = [] # list of lists with entries of form: [group_ID, LED_type, LED_count]
pixels = []
LEDs_on = False #flag if any LEDs are on
with open('config.csv') as config:
    csvreader = csv.reader(config)
    #print(csvreader)
    header_config = next(csvreader)
    #print(header_config)
    i = 0
    pca_count = 0
    sk_count = 0
    for row in csvreader:
        #print(F"recent row: {row}")
        if row[1] == 'SK6812':
            groups.append([row[1], int(row[2]), sk_count, pixel_count])
            group = []
            for i in range(int(row[2])):
                group.append([0,0,0,0])
            ListLEDs.append(group)
            pixel_count = pixel_count + int(row[2])
            sk_count = sk_count +1

        if row[1] == 'PCA9685':
            groups.append([row[1], int(row[2]), pca_count])
            ListLEDs.append([[0,0,0,0]])
            i2c = busio.I2C(board.SCL, board.SDA)
            pca = adafruit_pca9685.PCA9685(i2c)
            pca.frequency = 1000
            pca_count = pca_count + 1

pixels=neopixel.NeoPixel(pixel_pin, pixel_count, auto_write=False,
                         pixel_order=ORDER)

# for i in range(len(pca.channels)):
#    pca.channels[i*4].duty_cycle = 65535
pixels.fill((255,0,0,0))
pixels.show()
time.sleep(2)
pixels.fill((0,0,0,0))
pixels.show()
#for i in range(len(pca.channels)):
#    pca.channels[i].duty_cycle = 0


Speicherplaetze = []

with open('LED_Vals.csv') as file:
    csvreader = csv.reader(file)
    header_Speicherplaetze = next(csvreader)
    for row in csvreader:
        Speicherplaetze.append(row)

for i in range (len(Speicherplaetze)):
    for k in range (len(Speicherplaetze[1])):
        Speicherplaetze[i][k] = int(Speicherplaetze[i][k])

#print(Speicherplaetze)
#Button usage 
def button_verification_callback():
    global LEDs_on
    if (GPIO.input(BUTTON_GPIO) == 0):
        print(f'Button pressed, LED state: {LEDs_on}')
        if (LEDs_on == True): #Turn off if LEDs are on
            for i in range(len(groups)):
                LEDSetFunc(0,0,0,0,i,1000)
            return    
        elif (LEDs_on == False): #Turn on if LEDs are off
            for i in range(len(groups)):
                LEDSetFunc(0,0,0,0,i,0)
            return     
def button_pressed_callback(channel):
    t = threading.Timer(30e-03, button_verification_callback)
    t.start()
GPIO.add_event_detect(BUTTON_GPIO, GPIO.FALLING, 
    callback=button_pressed_callback, bouncetime=100)   
 
#Sets LED Values    
def LEDSetFunc(r, g, b, w, gruppe, speicheraufruf):
    global LEDs_on
 #   print(F"r:{r}, g:{g}, b:{b}, w:{w}")
  #  print(F"Gruppe: {gruppe}")
    if(gruppe == 1000):
        return()
    else:
        if(speicheraufruf == 1000):
            if (r != 0 or g != 0 or b != 0 or w != 0):
                LEDs_on = True
            else:
                LEDs_on = False    
            for i in range(len(ListLEDs[gruppe])):
                ListLEDs[gruppe][i][0] = r
                ListLEDs[gruppe][i][1] = g
                ListLEDs[gruppe][i][2] = b
                ListLEDs[gruppe][i][3] = w
            print(f'Manual colors LEDs_on flag: {LEDs_on}')
        else:
            if (Speicherplaetze[speicheraufruf][0] != 0 or Speicherplaetze[speicheraufruf][1] != 0 or 
            Speicherplaetze[speicheraufruf][2] != 0 or Speicherplaetze[speicheraufruf][3] != 0):
                LEDs_on = True
            else:
                LEDs_on = False    
            for i in range(len(ListLEDs[gruppe])):
                ListLEDs[gruppe][i][0] = Speicherplaetze[speicheraufruf][0]
                ListLEDs[gruppe][i][1] = Speicherplaetze[speicheraufruf][1]
                ListLEDs[gruppe][i][2] = Speicherplaetze[speicheraufruf][2]
                ListLEDs[gruppe][i][3] = Speicherplaetze[speicheraufruf][3]
            print(f'Storage recalled LEDs_on flag:{LEDs_on}')     
        #print(ListLEDs)
        for k in range(len(ListLEDs)):
            GroupVals = ListLEDs[k]
            Group = groups[k]
            if 'PCA9685' in Group[0]:
                # duty_cycle expects 0-65535, web UI sends 0-255 (255*257 = 65535)
                pca.channels[0+Group[2]*4].duty_cycle = GroupVals[0][0] * 257
                pca.channels[1+Group[2]*4].duty_cycle = GroupVals[0][1] * 257
                pca.channels[2+Group[2]*4].duty_cycle = GroupVals[0][2] * 257
                pca.channels[3+Group[2]*4].duty_cycle = GroupVals[0][3] * 257
            if 'SK6812' in Group[0]:
   #             print(F"Start LED: {Group[3]}")
    #            print(GroupVals)
     #           print(GroupVals[0][0])
                for i in range(len(GroupVals)):
                    pixels[i+Group[3]] = (GroupVals[i][0],GroupVals[i][1],
                                          GroupVals[i][2],GroupVals[i][3])
                pixels.show()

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







