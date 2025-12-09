import requests
from bs4 import BeautifulSoup

# Functie om knopen om te rekenen naar Beaufort
def knopen_naar_beaufort(knopen):
    if knopen < 1:
        return 0  # Geen wind
    elif knopen < 6:
        return 1  # Zwakke wind
    elif knopen < 11:
        return 2  # Matige wind
    elif knopen < 16:
        return 3  # Vrij krachtige wind
    elif knopen < 21:
        return 4  # Krachtige wind
    elif knopen < 27:
        return 5  # Vijfde kracht
    elif knopen < 33:
        return 6  # Zware wind
    elif knopen < 40:
        return 7  # Stormachtig
    else:
        return 8  # Storm

# URL van de website
url = "http://weer.zvnoordwijk.nl"

# Verzoek sturen naar de website
response = requests.get(url)

# Controleer of het verzoek succesvol was
if response.status_code == 200:
    # BeautifulSoup gebruiken om de HTML te parseren
    soup = BeautifulSoup(response.text, 'html.parser')

    # Zoek de sectie die de windsnelheid bevat
    wind_section = soup.find('div', class_='wind')
    if wind_section:
        # Zoek de waarde van de windsnelheid (vlaag)
        windsnelheid_text = wind_section.find('span', string="Windsnelheid ( vlaag)")
        if windsnelheid_text:
            # Haal de volgende sibling op die de waarde bevat
            windsnelheid_value = windsnelheid_text.find_next('span').text.strip()
            # Verwijder de eenheid 'kts' en converteer naar float
            windsnelheid_knopen = float(windsnelheid_value.replace('kts', '').strip())

            # Omrekenen naar Beaufort
            beaufort = knopen_naar_beaufort(windsnelheid_knopen)

            # Wegschrijven naar bestand
            with open('b_vlaag.txt', 'w') as file:
                file.write(str(beaufort))
            print("Windsnelheid omgezet naar Beaufort:", beaufort)
        else:
            print("Windsnelheid ( vlaag) niet gevonden in de sectie.")
    else:
        print("Windsectie niet gevonden op de pagina.")
else:
    print("Fout bij het ophalen van de pagina. Status code:")
