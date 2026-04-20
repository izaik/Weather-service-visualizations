import csv
from datetime import datetime

import matplotlib.pyplot as plt

# Load Death Valley Data
filename = 'data/death_valley_2018_simple.csv'
with open(filename) as f:
    reader = csv.reader(f)
    header_row = next(reader)

    # Get dates and high and low temperatures from this file
    dates, highs, lows = [], [], []
    for row in reader:
        current_date = datetime.strptime(row[2], '%Y-%m-%d')
        try:
            high = int(row[4])
            low = int(row[5])
        except ValueError:
            print(f"Missing data for {current_date}")
        else:
            dates.append(current_date)
            highs.append(high)
            lows.append(low)

# Load Sitka Data
filename_1 = 'data/sitka_weather_2018_simple.csv'
with open(filename_1) as f:
    reader = csv.reader(f)
    header_row = next(reader)

    # Get dates and high and low temperatures from this file
    dates_1, highs_1, lows_1 = [], [], []
    for row in reader:
        current_date = datetime.strptime(row[2], '%Y-%m-%d')
        try:
            high = int(row[5])
            low = int(row[6])
        except ValueError:
            print(f"Missing data for {current_date}")
        else:
            dates_1.append(current_date)
            highs_1.append(high)
            lows_1.append(low)

# Plot the high and low temperatures for Death Valley
plt.style.use('seaborn')
fig, ax = plt.subplots()
ax.plot(dates, highs, c='pink', alpha=0.5)
ax.plot(dates, lows, c='green', alpha=0.5)
ax.fill_between(dates, highs, lows, facecolor='green', alpha=0.1)
ax.plot(dates_1, highs_1, c='red', alpha=0.5)
ax.plot(dates_1, lows_1, c='blue', alpha=0.5)
ax.fill_between(dates_1, highs_1, lows_1, facecolor='blue', alpha=0.1)

# Format plot
title = "Daily high and low temperatures, 2018\n"
"Death Valley, CA vs Sitka, Alaska"
ax.set_title(title, fontsize=18)
ax.set_xlabel('', fontsize=16)
fig.autofmt_xdate()
ax.set_ylabel("Temperature (F)", fontsize=16)
ax.tick_params(axis='both', which='major', labelsize=16)

plt.show()