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


stdscr = curses.initscr()
curses.noecho()
curses.cbreak()
stdscr.keypad(True)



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

pca.frequency = 500

pca.channels[0].duty_cycle = 4096
time.sleep(2)
pca.channels[0].duty_cycle = 0



def LEDSetFunc(r, g, b, w, gruppe):

    ListLedValues[gruppe][0] = r
    ListLedValues[gruppe][1] = g
    ListLedValues[gruppe][2] = b
    ListLedValues[gruppe][3] = w

    print(ListLedValues)

    for k in range(gruppe+1):
        for i in range(4):
            ListLedValues12Bit[k][i] = int(101*(1.0145**(ListLedValues[k][i]))-20)

            if ListLedValues[k][i] == 0:
                ListLedValues12Bit[k][i] = 0

            Group = ListLEDs[k]
            Group[0].channels[Group[1][i]].duty_cycle = ListLedValues12Bit[k][i]

app = Flask(__name__)


@app.route("/")

def hello_world():

    return render_template('slider.html')


@app.route("/", methods=["POST"] )


def query(  ):

   LEDSetFunc(int(request.form['rot']), int(request.form['gruen']), int(request.form['blau']), int(request.form['weiss']), int(request.form['Gruppe']))
   print(request.form)
   return redirect(url_for("hello_world"))

def webapp():

    app.run(host='0.0.0.0')

th = threading.Thread(target=webapp)
th.start()

Colours = ["Red", "Green", "Blue", "White" ]
CurrentGroup = 0
CurrentColour = 0

for i in range(len(ListLEDs)):
    PreGroup = ListLEDs[i]
    for k in range(len(ListLedValues)):
        PreGroup[0].channels[PreGroup[1][k]].duty_cycle = ListLedValues[i][k]


try:
    while True:


        c = stdscr.getch()
        # print(c)

     #   for i in range(len(ListLEDs))
      #      for k in range(4)

       #         ListLedValues[]


        if c == curses.KEY_UP:
            ListLedValues[CurrentGroup][CurrentColour] += 1
            ListLedValues[CurrentGroup][CurrentColour]  = min(255, ListLedValues[CurrentGroup][CurrentColour])

        elif c == curses.KEY_DOWN:
            ListLedValues[CurrentGroup][CurrentColour] -= 1
            ListLedValues[CurrentGroup][CurrentColour]  = max(0, ListLedValues[CurrentGroup][CurrentColour])

        elif str.isdigit(chr(c)):
            CurrentGroup = int(chr(c))-1
            CurrentGroup = min(CurrentGroup, len(ListLEDs)-1)

        elif c == ord('r'):
            CurrentColour = 0

        elif c == ord ('g'):
            CurrentColour = 1

        elif c == ord ('b'):
            CurrentColour = 2

        elif c == ord ('w'):
            CurrentColour = 3

        ListLedValues12Bit[CurrentGroup][CurrentColour] = int(101*(1.015**(ListLedValues[CurrentGroup][CurrentColour]))-20)

        if ListLedValues[CurrentGroup][CurrentColour] == 0:

                ListLedValues12Bit[CurrentGroup][CurrentColour] = 0


        for i in range(4):

             stdscr.addstr(i, 0, f"{Colours[i]:<6}, {ListLedValues[CurrentGroup][i]:<10}, {i:<3}, {'12-bit-Wert:':<15}, {ListLedValues12Bit[CurrentGroup][i]:<4}")
             stdscr.addstr(i+8, 0, f"{'Actual Registers: ':<20}, {pca.channels[i].duty_cycle:<4}")



        stdscr.addstr(6, 0, f"Gruppe: {CurrentGroup+1:<2}")
        #stdscr.addstr(8, 0, f: {ValDict:<80}" )
        Group = ListLEDs[CurrentGroup]
        Group[0].channels[Group[1][CurrentColour]].duty_cycle = ListLedValues12Bit[CurrentGroup][CurrentColour]
        #int(2**(ListLedValues[CurrentGroup][CurrentColour]/16))



except KeyboardInterrupt:
    print("Done")

curses.nocbreak()
stdscr.keypad(False)
curses.echo()
curses.endwin()
