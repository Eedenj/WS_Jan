#!/usr/bin/python3
# Deze module zorgt voor:
## Test automatisch transfer
# 1. Forecast
# 2. Zeewater Temperatuur
# 3. Maan

from datetime import *
from datetime import datetime as dt
import datetime
import re
import os
import csv
import time
import datetime
import werkzeug
werkzeug.cached_property = werkzeug.utils.cached_property
from robobrowser import RoboBrowser
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2TkAgg
from matplotlib.figure import Figure
from matplotlib.dates import DateFormatter
import shutil
import warnings
from bs4 import BeautifulSoup

# Abend check:
# Kijk of er een abend file abend3 bestaat in deze map
# Als deze bestaat dan is deze job abnormaal afgelopen en kopier je abend3 naar de screen map
# Als deze niet bestat dan creer je abend3 in deze map.
# Aan het einde van deze job verwijder je abend3
path = '/home/pi/Weerstation/02.Bestanden/b_abend3'
check_file = os.path.isfile(path)
if check_file == True:
    print ("Foutsituatie")
    file = open("/home/pi/Weerstation/05.Screen/b_abend3", "w")
file = open("/home/pi/Weerstation/02.Bestanden/b_abend3", "w")
# Suppress BeautifulSoup warning messages
warnings.filterwarnings("ignore", category=UserWarning, module='bs4')
#Print datum en tijd tbv loggine
now= (datetime.datetime.now())
print (now,end="")



#1. Forecast
browser = RoboBrowser(history=True,max_age=0)
browser.open('https://weerlive.nl/weer.php?plaatsnaam=Noordwijk', verify=False)
src = str(browser.parsed())
start = '<b>Verwachting vandaag: </b>'
x=src.find(start)
z=x+100 # vergroten als de tekst niet meer past.
#bovenstaand bepaalt de lengte van het veld. Kijk even aan.
y=(src[x:z])
einde = "</div><div style="
w=src.find(einde)
q=(src[x:w])
strip1 = q.replace("<b>Verwachting vandaag: </b>","")
file = open("/home/pi/Weerstation/02.Bestanden/b_forecast", "w")
file.write(strip1)
file.close()
print ("# Forecast",strip1,end="")


# 2. Uitvragen zeewater temperatuur

## Aangepast op 25-02-2021 vanwege het feit dat de ZVN onjuiste waarde geeft.##
browser = RoboBrowser(history=True,max_age=0)
browser.open('https://nl.surf-forecast.com/breaks/Katwijkaan-Zee/seatemp',verify=False)
src = str(browser.parsed())
start ='De watertemperatuur vandaag in Katwijk aan Zee is <span class="sea-temp__forecast-text sea-temp__forecast-text--hero"><span class="temp">'
end = '</span>'
#print (start)
result = re.search('%s(.*)%s' % (start, end), src).group(1)

# Je originele string


# Vind de index van het woord 'span' en houd alles ervoor
index_span = result.find('</span>')

# Als 'span' gevonden is, knip dan de string af tot de gevonden index (plus de lengte van 'span')
if index_span != -1:
    result = result[:index_span + len('</span>')]
else:
    result = result  # Als 'span' niet gevonden wordt, geef de originele string terug

result = result.replace("</span>","")
file = open("/home/pi/Weerstation/02.Bestanden/b_zeew01", "w")
file.write(result)
file.close()
print ("# Zeewater",result,end="")



## 3. Maanstand vanaf Internet.
import requests
import re

# URL van de pagina
url = "https://theskylive.com/moon-today"

# Haal de inhoud van de URL op
response = requests.get(url)
if response.status_code == 200:
    content = response.text  # HTML inhoud van de pagina
    
    

    # Zoek naar de tekst tussen "The Moon Today:" en "</title>"
    match = re.search(r"<title>Moon Phase Today:(.*?)</title>", content, re.DOTALL)
    if match:
        tekst = match.group(1).strip()  # Verwijdert overtollige spaties of nieuwe regels
        tekst = tekst.replace(" | TheSkyLive","")
        # Print de gevonden tekst
        

        # Sla de tekst op in een bestand
        file = open("/home/pi/Weerstation/02.Bestanden/b_maanstand", "w") 
        #print("Tekst opgeslagen in resultaat.txt")
        file.write( tekst)
        print ("#Maanstand "+ tekst)
        file.close()
    






os.remove("/home/pi/Weerstation/02.Bestanden/b_abend3")
path = '/home/pi/Weerstation/05.Screen/b_abend3'
check_file2 = os.path.isfile(path)
if check_file2 == True:
    os.remove("/home/pi/Weerstation/05.Screen/b_abend3")




