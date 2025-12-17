import json, math, matplotlib.pyplot as plt, folium, numpy as np
from folium.plugins import HeatMap

# Carico dati
with open("meteorites.json", "r") as f:
    meteoriti = json.load(f)
print(f"Meteoriti caricate: {len(meteoriti)}")

# Masse valide
masse = [m["mass"] for m in meteoriti if isinstance(m.get("mass"), (int,float)) and not math.isnan(m["mass"])]
print(f"Meteoriti con massa valida: {len(masse)}")

# Istogrammi
for bins in [50,20,100]:
    plt.figure()
    plt.hist(masse, bins=bins, color="skyblue", edgecolor="black")
    plt.xlabel("Massa del meteorite (g)"); plt.ylabel("Numero di meteoriti")
    plt.title(f"Distribuzione delle masse - {bins} intervalli")
    plt.show()

plt.figure()
plt.hist(masse, bins=50, color="salmon", edgecolor="black")
plt.yscale("log")
plt.xlabel("Massa del meteorite (g)"); plt.ylabel("Numero di meteoriti (scala log)")
plt.title("Distribuzione delle masse (scala logaritmica)")
plt.show()

# Coordinate valide
coords = [(m["lat"], m["long"], m.get("name","Senza nome")) 
          for m in meteoriti if isinstance(m.get("lat"),(int,float)) 
          and isinstance(m.get("long"),(int,float)) and not math.isnan(m["lat"])]

if coords:
    centro_lat, centro_lon = np.mean([c[0] for c in coords]), np.mean([c[1] for c in coords])

    # Mappa marker singoli
    m_marker = folium.Map(location=[centro_lat, centro_lon], zoom_start=2, tiles="CartoDB positron")
    for lat, lon, nome in coords:
        folium.CircleMarker(location=[lat, lon], radius=4, color="blue",
                            fill=True, fill_color="cyan", fill_opacity=0.7, popup=nome).add_to(m_marker)
    m_marker.save("mappa.html")
    print("Mappa salvata ")

    # Mappa di calore
    m_calore = folium.Map(location=[centro_lat, centro_lon], zoom_start=2, tiles="OpenStreetMap")
    HeatMap([(lat, lon) for lat, lon, _ in coords], radius=15).add_to(m_calore)
    m_calore.save("mappaCalore.html")
    print("Mappa salvata")
