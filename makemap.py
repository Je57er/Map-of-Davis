import folium

fig = folium.Figure(width=800, height=600)
m = folium.Map(location=[38.5434, -121.7413], zoom_start=15)
fig.add_child(m)

folium.Marker(
    [38.5434, -121.7413],
    popup="Philz Coffee",
    tooltip="Philz Coffee",
).add_to(m)

fig.save("map.html")
