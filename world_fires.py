import csv

from plotly.graph_objs import Scattergeo, Layout
from plotly import offline

# Explore the structure of the data
filename = 'data/world_fires_1_day.csv'
with open(filename) as f:
    reader = csv.reader(f)
    header_row = next(reader)

    # Get latitude, longitude and brightness index
    for index, column_header in enumerate(header_row):
        if column_header == 'latitude':
            latitude = index
        if column_header == 'longitude':
            longitude = index
        if column_header == 'brightness':
            brightness = index

    # Get latitude, longitude and brightness from file
    lats, lons, brights = [], [], []
    for row in reader:
        lat = float(row[latitude])
        lon = float(row[longitude])
        bright = float(row[brightness])
        lats.append(lat)
        lons.append(lon)
        brights.append(bright)

# Map the fires
data = [{
    'type': 'scattergeo',
    'lon': lons,
    'lat': lats,
    'text': f'Brightness: {bright}',
    'marker': {
        'size': 4,
        'color': brights,
        'colorscale': 'YlOrRd',
        'colorbar': {'title': 'Brightness'}
    },
}]
my_layout = Layout(title='World Fires in a Single Day')

fig = {'data': data, 'layout': my_layout}
offline.plot(fig, filename='global_fires.html')