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


pca.frequency = 1000


Colours = ["Red", "Green", "Blue", "White" ]
#led_channel1 = pca.channels[0]
#led_channel2 = pca.channels[8]
#led_channel2.duty_cycle = i
CurrentGroup = 0
CurrentCoulour = 0

try:
    while True:



        c = stdscr.getch()
        # print(c)

        if c == curses.KEY_UP:
            ListLedValues[CurrentGroup][CurrentCoulour] += 1
            ListLedValues[CurrentGroup][CurrentCoulour]  = min(255, ListLedValues[CurrentGroup][CurrentCoulour])

        elif c == curses.KEY_DOWN:
            ListLedValues[CurrentGroup][CurrentCoulour] -= 1
            ListLedValues[CurrentGroup][CurrentCoulour]  = max(0, ListLedValues[CurrentGroup][CurrentCoulour])

        elif str.isdigit(chr(c)):
            CurrentGroup = int(chr(c))-1
            CurrentGroup = min(CurrentGroup, len(ListLEDs)-1)

        elif c == ord('r'):
            CurrentCoulour = 0

        elif c == ord ('g'):
            CurrentCoulour = 1

        elif c == ord ('b'):
            CurrentCoulour = 2

        elif c == ord ('w'):
            CurrentCoulour = 3

#        y = 2**(i/16.0)
        for i in range(4):
            stdscr.addstr(i, 0, f"{Colours[i]:<6}: {ListLedValues[CurrentGroup][i]:<10}, {i:<3}")
        stdscr.addstr(6, 0, f"Gruppe: {CurrentGroup+1:<2}")
        Group = ListLEDs[CurrentGroup]
        Group[0].channels[Group[1][CurrentCoulour]].duty_cycle = int(2**(ListLedValues[CurrentGroup][CurrentCoulour]/16))


except KeyboardInterrupt:
    print("Done")

curses.nocbreak()
stdscr.keypad(False)
curses.echo()
#led_channel2.duty_cycle = 0
curses.endwin()
