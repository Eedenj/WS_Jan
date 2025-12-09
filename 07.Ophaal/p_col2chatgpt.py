import os
import shutil
import re
import csv
import datetime
from robobrowser import RoboBrowser
import matplotlib.pyplot as plt
import warnings

warnings.filterwarnings("ignore", category=UserWarning, module='bs4')

# Globale constanten
BASE_DIR = "/home/pi/Weerstation/"
FILES_DIR = os.path.join(BASE_DIR, "02.Bestanden")
SCREEN_DIR = os.path.join(BASE_DIR, "05.Screen")
ABEND_FILE = os.path.join(FILES_DIR, "b_abend2")
SORTED_BAROMETER_FILE = os.path.join(FILES_DIR, "b_pres02-sort")

# Utility functies
def create_file_if_not_exists(file_path):
    """Creëert een leeg bestand als het niet bestaat."""
    if not os.path.isfile(file_path):
        open(file_path, "w").close()

def write_to_file(file_path, content):
    """Schrijft inhoud naar een bestand."""
    with open(file_path, "w") as file:
        file.write(content)

def read_file_lines(file_path):
    """Leest lijnen van een bestand en retourneert een lijst."""
    with open(file_path, "r") as file:
        return file.readlines()

def clean_html(html):
    """Verwijdert HTML-tags uit een string."""
    return re.sub(r"<[^>]*>", "", html).strip()

# 1. Abend-check
def check_abend():
    """Controleert op abendstatus en creëert de vlag indien nodig."""
    if os.path.isfile(ABEND_FILE):
        print("Foutsituatie")
        shutil.copy(ABEND_FILE, os.path.join(SCREEN_DIR, "b_abend2"))
    create_file_if_not_exists(ABEND_FILE)

# 2. Barometerdata sorteren en grafiek genereren
def process_barometer():
    """Verwerkt barometerdata en genereert een grafiek."""
    barometer_file = os.path.join(FILES_DIR, "b_pres02")
    sorted_file = sorted(read_file_lines(barometer_file), key=lambda line: int(line.strip().split(",")[0]))

    # Schrijf het gesorteerde bestand
    with open(SORTED_BAROMETER_FILE, "w") as file:
        file.writelines(sorted_file)

    # Bereken Hoog en Laag
    Hoog1 = int(sorted_file[-1].strip().split(",")[0]) + 5
    Laag1 = int(sorted_file[0].strip().split(",")[0]) - 5

    # Grafiek genereren
    y_values = [int(line.strip().split(",")[0]) for line in sorted_file]
    x_values = [datetime.datetime.now() + datetime.timedelta(minutes=10 * i) for i in range(len(y_values))]

    plt.figure(figsize=(3, 2))
    plt.plot(x_values, y_values, color='blue')
    plt.ylim([Laag1, Hoog1])
    plt.title("Barometer Luchtdruk")
    plt.xlabel("Tijd")
    plt.ylabel("Luchtdruk")
    plt.tight_layout()
    plt.savefig(os.path.join(SCREEN_DIR, "b_barometer.png"), transparent=True)

# 3. Weeralarm ophalen
def fetch_weeralarm():
    """Haalt het weeralarm op en verwerkt dit."""
    browser = RoboBrowser(history=True, max_age=0)
    browser.open('http://arduino.reshift.nl/weeralarm.php?regio=zuid-holland', verify=False)
    src = str(browser.parsed())

    # Zoek naar alarmkleur
    for color in ["green", "yellow", "orange", "red"]:
        if color in src:
            write_to_file(os.path.join(FILES_DIR, "b_weeralarm"), color)
            print(f"# Weeralarm {color}")
            shutil.copyfile(
                os.path.join(SCREEN_DIR, f"b_{color}.png"),
                os.path.join(SCREEN_DIR, "b_weera_indicator.png")
            )
            break

# 4. Temperatuur strand ophalen
def fetch_temperature(src):
    """Haalt de temperatuur van het strand op."""
    start = '<td>Temperatuur</td>'
    x = src.find(start)
    z = x + 34
    temperature = clean_html(src[x:z])
    write_to_file(os.path.join(FILES_DIR, "b_temp01"), temperature)
    print(f"# Temp Strand {temperature}")

# 5. Getijden ophalen
def fetch_tides():
    """Haalt getijdeninformatie op."""
    browser = RoboBrowser(history=True, max_age=0)
    browser.open('https://www.waar-je-zwemmen.nl/europa/nederland/katwijk-aan-zee/tides.html', verify=False)
    src = str(browser.parsed())

    start = '<h3>Het volgende getij in Katwijk aan Zee zal'
    end = 'Getijhoogte'
    match = re.search(f'{start}(.*?){end}', src)
    if match:
        result = match.group(1).replace(" ", ",").replace("b>", "").replace("<", ",")
        fields = result.split(",")
        getij = fields[1] if len(fields) > 1 else "Onbekend"
        tijdstip = fields[21] if len(fields) > 21 else "Onbekend"

        write_to_file(os.path.join(FILES_DIR, "b_getij_hooglaag"), getij)
        write_to_file(os.path.join(FILES_DIR, "b_getij_tijdstip"), tijdstip)

        print(f"## Getij {getij}")
        print(f"## Getij tijd {tijdstip}")

        # Kopieer de juiste afbeelding
        if getij == "hoogtij":
            shutil.copyfile(os.path.join(SCREEN_DIR, "vloed1.png"), os.path.join(SCREEN_DIR, "b_getij_indicator.png"))
        elif getij == "laagtij":
            shutil.copyfile(os.path.join(SCREEN_DIR, "eb1.png"), os.path.join(SCREEN_DIR, "b_getij_indicator.png"))

# Main script
if __name__ == "__main__":
    check_abend()
    process_barometer()
    fetch_weeralarm()
    fetch_tides()
