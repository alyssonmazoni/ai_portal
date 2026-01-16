import pandas as pd
import folium
from folium.plugins import MarkerCluster

df = pd.read_csv('institutions_ai.csv')

# Define a map centered roughly in Latin America
latam_center = [ -15.0, -60.0 ]
m = folium.Map(location=latam_center, zoom_start=3, tiles='CartoDB positron')

# Add a cluster for better visualization when points overlap
marker_cluster = MarkerCluster().add_to(m)

# Add each institution as a marker
for _, row in df.iterrows():
    folium.Marker(
        location=[row['latitude'], row['longitude']],
        popup=folium.Popup(f"<b>{row['institution']}</b><br>{row['country']}"+'\nAutores: '+str(row['researchers'])+
          '\nTrabalhos: '+str(row['works'])+
          '\nTipo: '+str(row['type']), max_width=250),
        tooltip=row['institution'],
    ).add_to(marker_cluster)

# Display the map (in Jupyter Notebook or save as HTML)
m.save('latin_america_institutions.html')
m
