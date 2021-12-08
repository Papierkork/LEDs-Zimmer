import curses
import board
import busio
import adafruit_pca9685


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

pca.frequency = 1000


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

        ListLedValues12Bit[CurrentGroup][CurrentColour] = int(30*(1.0195**(ListLedValues[CurrentGroup][CurrentColour]))+50)

        if ListLedValues[CurrentGroup][CurrentColour] == 0:

                ListLedValues12Bit[CurrentGroup][CurrentColour] = 0


        for i in range(4):

                stdscr.addstr(i, 0, f"{Colours[i]:<6}: {ListLedValues[CurrentGroup][i]:<10}, {i:<3}, {'12-bit-Wert:':<15}, {ListLedValues12Bit[CurrentGroup][i]:<4}")

        stdscr.addstr(6, 0, f"Gruppe: {CurrentGroup+1:<2}")
        Group = ListLEDs[CurrentGroup]
        Group[0].channels[Group[1][CurrentColour]].duty_cycle = ListLedValues12Bit[CurrentGroup][CurrentColour]
        #int(2**(ListLedValues[CurrentGroup][CurrentColour]/16))



except KeyboardInterrupt:
    print("Done")

curses.nocbreak()
stdscr.keypad(False)
curses.echo()
curses.endwin()
