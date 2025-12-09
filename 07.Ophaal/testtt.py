import requests
from bs4 import BeautifulSoup

def fetch_gevoelstemperatuur(url, output_file):
    try:
        # HTML-pagina ophalen
        response = requests.get(url)
        response.raise_for_status()  # Foutcontrole

        # Pagina parseren
        soup = BeautifulSoup(response.text, 'html.parser')

        # Zoek de gevoelstemperatuur (CSS-selector kan aangepast worden)
        gevoel_temp_element = soup.find('span', id='feels_like_temp')  # Pas aan naar juiste ID of class

        if gevoel_temp_element:
            gevoelstemperatuur = gevoel_temp_element.text.strip()
            print(f"Gevoelstemperatuur: {gevoelstemperatuur}")

            # Wegschrijven naar bestand
            with open(output_file, 'w') as file:
                file.write(f"Gevoelstemperatuur: {gevoelstemperatuur}\n")

            print(f"Gevoelstemperatuur succesvol opgeslagen in {output_file}.")
        else:
            print("Gevoelstemperatuur niet gevonden op de pagina.")

    except requests.RequestException as e:
        print(f"Fout bij het ophalen van de pagina: {e}")
    except Exception as e:
        print(f"Er is een fout opgetreden: {e}")

# URL van de website en bestandsnaam
url = "https://weer.zvnoordwijk.nl/index"
output_file = "zeew01"

fetch_gevoelstemperatuur(url, output_file)
