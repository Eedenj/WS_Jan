import requests
from bs4 import BeautifulSoup

# Functie om knopen om te rekenen naar Beaufort
def knopen_naar_beaufort(knopen):
    if knopen < 1:
        return 0  # Windstil
    elif knopen < 6:
        return 1  # Zwak
    elif knopen < 11:
        return 2  # Zwak
    elif knopen < 16:
        return 3  # Matig
    elif knopen < 21:
        return 4  # Matig
    elif knopen < 27:
        return 5  # Vrij krachtig
    elif knopen < 33:
        return 6  # Krachtig
    elif knopen < 40:
        return 7  # Hard
    elif knopen < 47:
        return 8  # Stormachtig
    else:
        return 9  # Storm

# URL van de website
url = "http://weer.zvnoordwijk.nl"

# Verzoek sturen naar de website
response = requests.get(url)

# Controleer of het verzoek succesvol was
if response.status_code == 200:
    # BeautifulSoup gebruiken om de HTML te parseren
    soup = BeautifulSoup(response.text, 'html.parser')

    # Zoek naar de rij met de klasse 'td_wind_data'
    wind_data_row = soup.find('tr', class_='td_wind_data')
    if wind_data_row:
        # Zoek naar alle <td> elementen in deze rij
        td_elements = wind_data_row.find_all('td')
        if len(td_elements) >= 2:
            # Haal de tekst op uit de tweede <td> (Windsnelheid ( vlaag))
            windsnelheid_value = td_elements[1].text.strip()

            # Verwijder de eenheid 'kts' en converteer naar float
            windsnelheid_knopen = float(windsnelheid_value.replace('kts', '').replace('&nbsp;', '') .replace (",",".").strip())

            # Omrekenen naar Beaufort
            beaufort = knopen_naar_beaufort(windsnelheid_knopen)

            # Wegschrijven naar bestand
            with open('/home/pi/Weerstation/02.Bestanden/b_vlaag.txt', 'w') as file:
                file.write(str(beaufort))
            print("Windkracht omgezet naar Beaufort:")
            print (beaufort)
        else:
            print("Niet genoeg <td> elementen gevonden in de rij.")
    else:
        print("Rij met klasse 'td_wind_data' niet gevonden op de pagina.")
else:
    print("Fout bij het ophalen van de pagina. Status code:")
    print (response.status_code)
