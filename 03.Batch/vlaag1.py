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
url = "https://weer.zvnoordwijk.nl"

# Verzoek sturen naar de website
response = requests.get(url)

# Controleer of het verzoek succesvol was
if response.status_code == 200:
    # BeautifulSoup gebruiken om de HTML te parseren
    soup = BeautifulSoup(response.text, 'html.parser')
    print (soup)

    # Zoek de waarde van de windsnelheid (vlaag)
    # Dit kan afhankelijk van de HTML-structuur aangepast worden
    windsnelheid_element = soup.find('span', string="<td>")
    print (windsnelheid_element)
    if windsnelheid_element:
        windsnelheid_knopen = float(windsnelheid_element.find_next('span').text.split()[0])  # Veronderstelt dat de snelheid in knopen wordt weergegeven

        # Omrekenen naar Beaufort
        beaufort = knopen_naar_beaufort(windsnelheid_knopen)

        # Wegschrijven naar bestand
        with open('b_vlaag.txt', 'w') as file:
            file.write(str(beaufort))
        
        # Oude string formatting methode gebruiken
        print("Windsnelheid omgezet naar Beaufort: {}".format(beaufort))
    else:
        print("Windsnelheid niet gevonden op de pagina.")
else:
    print("Fout bij het ophalen van de pagina. Status code: {}".format(response.status_code))
