# --- 1. Configuratie ---
import matplotlib
matplotlib.use('Agg')   # verplicht vóór pyplot

import matplotlib.pyplot as plt
import matplotlib.dates as mdates

import urllib.request
import datetime

# Locatie
lat = 52.241
lon = 4.431

# Outputbestand
OUTPUT_FILENAME = "/home/pi/Weerstation/05.Screen/b_regenradar.png"

# Plot instellingen
MAX_RAIN_LIMIT = 5.0
FIGURE_SIZE = (3, 2)
FONT_SIZE = 6


# --- 1b. kleuren op basis van intensiteit ---
def get_color_for_rain(mm_per_hour):
    mm_per_hour = round(mm_per_hour, 2)
    print (mm_per_hour);
    if mm_per_hour == 0:
        return 'yellow'
    elif 0.1 < mm_per_hour <= 0.25:
        return 'green'
    elif 0.25 < mm_per_hour <= 1.0:
        return 'salmon'
    elif 1.0 < mm_per_hour <= 2.5:
        return 'orange'
    else:
        return 'red'


# --- 2. Data ophalen ---
def get_rain_data(lat, lon):
    url = "https://gps.buienradar.nl/getrr.php?lat={}&lon={}".format(lat, lon)

    try:
        with urllib.request.urlopen(url) as response:
            raw = response.read().decode("utf-8")
    except Exception as e:
        print("Fout bij ophalen data:", e)
        return []

    data = []
    today = datetime.date.today()
    processed = 0

    for line in raw.strip().split("\n"):
       
        if "|" not in line:
            continue

        try:
            intensity_code_str, time_str = line.split("|")
            intensity_code = int(intensity_code_str)

            forecast_time = datetime.datetime.strptime(time_str, '%H:%M')
            forecast_time = datetime.datetime.combine(today, forecast_time.time())

            mmph = 10 ** ((intensity_code - 109) / 32.0)

            data.append((forecast_time, mmph))
            processed += 1

        except:
            continue

    print("➡ Verwerkte datapunten:", processed)
    return data


# --- 3. Plot ---
def plot_rain_forecast(data, filename):
    if not data:
        print("❌ Geen data beschikbaar.")
        return

    times = [d[0] for d in data]
    values = [d[1] for d in data]

    fig, ax = plt.subplots(figsize=FIGURE_SIZE)
    plt.rcParams.update({'font.size': FONT_SIZE})

    ax.set_ylim(0, MAX_RAIN_LIMIT)

    # --- Achtergrondkleur uit hoogste waarde ---
    max_value = max(values)
    bg = get_color_for_rain(max_value)

    # Assen achtergrondkleur – compatibel voor oude Matplotlib
    try:
        ax.set_facecolor(bg)                # nieuw
    except AttributeError:
        ax.set_axis_bgcolor(bg)             # oud (Python 3.4)

    # Volledige figuur-achtergrond
    fig.patch.set_facecolor(bg)

    # --- Lijn + vlak ---
    ax.fill_between(times, values, color='blue', alpha=0.6)
    ax.plot(times, values, color='darkblue', linewidth=1)

    # --- Titels en labels (wit + vet) ---
    ax.set_title("Verwachte Neerslag", color="white", fontweight="bold")
    ax.set_xlabel("Tijdstip", color="white", fontweight="bold")
    ax.set_ylabel("mm/u", color="white", fontweight="bold")

    # --- Tick labels wit + vet ---
    for label in ax.get_xticklabels() + ax.get_yticklabels():
        label.set_color("white")
        label.set_fontweight("bold")

    # --- Grid wit ---
    ax.grid(color="white", linestyle="--", linewidth=0.5, alpha=0.5)

    # --- As-randen wit ---
    for spine in ax.spines.values():
        spine.set_edgecolor("white")

    # Tijd as formatter
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    plt.xticks(rotation=45, ha='right')

    plt.tight_layout()
    fig.savefig(filename, facecolor=bg)

    print("✅ Grafiek opgeslagen als:", filename)


# --- 4. Main ---
if __name__ == "__main__":
    print("Data ophalen...")
    data = get_rain_data(lat, lon)
    plot_rain_forecast(data, OUTPUT_FILENAME)
