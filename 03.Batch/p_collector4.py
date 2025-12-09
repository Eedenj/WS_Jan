import requests
import math
from datetime import datetime

API_URL = "https://api.open-meteo.com/v1/forecast?latitude=52.222&longitude=4.437&current_weather=true"
OUTPUT_FILE = "windkr-ng.txt"
BASE = "/home/pi/Weerstation/02.Bestanden/"

def degrees_to_wind_direction(deg):
    directions = [
        "N", "NNE", "NE", "ENE",
        "E", "ESE", "SE", "SSE",
        "S", "SSW", "SW", "WSW",
        "W", "WNW", "NW", "NNW"
    ]
    index = int((deg + 11.25) / 22.5) % 16
    return directions[index]

def wind_to_beaufort(speed_kmh):
    beaufort_scale = [
        (1, 0), (5, 1), (11, 2), (19, 3),
        (28, 4), (38, 5), (49, 6), (61, 7),
        (74, 8), (88, 9), (102, 10), (117, 11),
        (999, 12)
    ]
    for limit, bft in beaufort_scale:
        if speed_kmh <= limit:
            return bft
    return 12

def windchill_temperature(temp_c, wind_kmh):
    try:
        T = float(temp_c)
        v = float(wind_kmh)
    except Exception:
        return temp_c

    if T <= 10.0 and v > 4.8:
        wc = 13.12 + 0.6215 * T - 11.37 * (v ** 0.16) + 0.3965 * T * (v ** 0.16)
        return round(wc, 1)
    else:
        return round(T, 1)

try:
    r = requests.get(API_URL, timeout=10)
    data = r.json()

    current = data.get("current_weather", {})

    temp = current.get("temperature")
    windspeed = current.get("windspeed")
    winddir = current.get("winddirection")

    wind_direction_text = degrees_to_wind_direction(winddir)
    beaufort = wind_to_beaufort(windspeed)
    gevoel = windchill_temperature(temp, windspeed)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    line = "{} | Temp: {:.1f} °C | Gevoel: {:.1f} °C | Wind: {:.1f} km/h ({} Bft) | Richting: {}° ({})\n".format(
        timestamp, temp, gevoel, windspeed, beaufort, winddir, wind_direction_text
    )

    print(line.strip())

    # Logregel aan het bestand toevoegen
    with open(OUTPUT_FILE, "a") as f:
        f.write(line)

    # Wegschrijven naar bestanden
    with open(BASE + "b_temp01", "w") as f:
        f.write(str(temp))

    with open(BASE + ""/home/pi/Weerstation/02.Bestanden/b_gevoels.txt", "w") as f:
        f.write(str(round(gevoel, 1)))

    with open(BASE + "b_windk", "w") as f:
        f.write(str(beaufort))

    with open(BASE + "b_windr_roos", "w") as f:
        f.write(wind_direction_text)

except Exception as e:
    print("Fout bij ophalen of verwerken: {}".format(e))
