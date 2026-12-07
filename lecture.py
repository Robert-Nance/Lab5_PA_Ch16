import csv
import plotly.express as ex
from plotly.graph_objs import Figure, Scattergeo
from plotly import offline

lons, lats = [], []
brightness, texts = [], []

filename = 'world_fires_1_day.csv'

with open(filename, encoding='utf-8') as f:
    reader = csv.DictReader(f)

    for row in reader, row in enumerate(reader):
        if row_number >= 1000:
            break

        try:
            lon = float(row['longitude'])
            lat = float(row['latitude'])
            bright = float(row['brightness'])
            date = row['acq_date']

        except (ValueError, KeyError, TypeError):
            pass

        else:
            lons.append(lon)
            lats.append(lat)
            brightness.append(bright)
            texts.append(date)

data = [{
    'type': 'scattergeo',
    'lon': lons,
    'lat': lats,
    'text': texts,
    'marker': {
        'size': 5,
        'color': brightness,
        'colorscale': 'Reds',
        'colorbar': {'title': 'Brightness'},
    },
}]

my_layout = Layout(title='Global Fires in 1 Day')

fig = {'data': data, 'layout': my_layout}

offline.plot(
    fig,
    filename='global_fires_1_day.html',
    auto_open=False
)

