import csv
from datetime import datetime

import matplotlib.pyplot as plt

filename = 'data/san_francisco_2018.csv'
with open(filename) as f:
    reader = csv.reader(f)
    header_row = next(reader)

    for index, column_header in enumerate(header_row):
        if column_header == 'NAME':
            name = index
        if column_header == 'DATE':
            date = index
        if column_header == 'TMAX':
            tmax = index
        if column_header == 'TMIN':
            tmin = index

    # Get dates and high and low temperatures from this file
    dates, highs, lows = [], [], []
    for row in reader:
        station_name = row[name]
        current_date = datetime.strptime(row[date], '%Y-%m-%d')
        high = int(row[tmax])
        low = int(row[tmin])
        dates.append(current_date)
        highs.append(high)
        lows.append(low)

# Plot the high and low temperatures
plt.style.use('seaborn')
fig, ax = plt.subplots()
ax.plot(dates, highs, c='red', alpha=0.5)
ax.plot(dates, lows, c='blue', alpha=0.5)
ax.fill_between(dates, highs, lows, facecolor='blue', alpha=0.1)

# Format plot
ax.set_title(f"Daily high and low temperatures, {station_name} 2018", fontsize=24)
ax.set_xlabel('', fontsize=16)
fig.autofmt_xdate()
ax.set_ylabel("Temperature (F)", fontsize=16)
ax.tick_params(axis='both', which='major', labelsize=16)

plt.show()