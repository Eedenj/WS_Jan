import requests
import re

# URL van de pagina
url = "https://theskylive.com/moon-today"

# Haal de inhoud van de URL op
response = requests.get(url)
if response.status_code == 200:
    content = response.text  # HTML inhoud van de pagina

    # Zoek naar de tekst tussen "The Moon Today:" en "</title>"
    match = re.search(r"<title>The Moon Today:(.*?)</title>", content, re.DOTALL)
    if match:
        tekst = match.group(1).strip()  # Verwijdert overtollige spaties of nieuwe regels

        # Print de gevonden tekst
        print(f"Gevonden tekst: {tekst}")

        # Sla de tekst op in een bestand
        with open("resultaat.txt", "w", encoding="utf-8") as output:
            output.write(tekst)
        print("Tekst opgeslagen in resultaat.txt")
    else:
        print("Geen overeenkomende tekst gevonden in de pagina.")
else:
    print(f"Fout bij ophalen van de URL: {response.status_code}")

