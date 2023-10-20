import csv

file = open('LED_Vals.csv')

csvreader = csv.reader(file)

header = []
header = next(csvreader)
print(header)

channels = []
for row in  csvreader:
        channels.append(row)
print(channels)

file.close()

with open('LED_Vals.csv', 'w') as file:

    recentVals = [[100, 120, 240, 241], [102, 204, 402, 210], [108, 204, 502, 210], [490, 201, 204, 21]]

    csvwriter = csv.writer(file)
    csvwriter.writerow(header)
    csvwriter.writerows(recentVals)

with open('LED_Vals.csv') as file:

    LED_csvreader = csv.reader(file)
    header = next(LED_csvreader)
    print(header)
    channels = []
    for row in  LED_csvreader:
        channels.append(row)

    print(channels)






