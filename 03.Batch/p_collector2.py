#!/usr/bin/python3
# Deze module zorgt voor:
# 1. Sorteren barometerdruk t.b.v. opozetten grafiek
# 2. Uitvragen weeralarm
# 3. Uitvragen windrichtig
# 4. Uitvragen windkracht
# 5. Temperatuur strand
# 6. Gevoelstemperatuur
# 7. Getijden
# Changelog:
# 14-9-2023 doet de site het van de ZVN het weer. Alles weer teruggebouwd.


from datetime import *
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
os.system("DISPLAY=:0 scrot /home/pi/Weerstation/01.Logging/Screenshot.png")


# Abend check:
# Kijk of er een abend file abend3 bestaat in deze map
# Als deze bestaat dan is deze job abnormaal afgelopen en kopier je abend3 naar de screen map
# Als deze niet bestat dan creer je abend3 in deze map.
# Aan het einde van deze job verwijder je abend3
path = '/home/pi/Weerstation/02.Bestanden/b_abend2'
check_file = os.path.isfile(path)
#print(check_file)
if check_file == True:
    print ("Foutsituatie")
    file = open("/home/pi/Weerstation/05.Screen/b_abend2", "w")
file = open("/home/pi/Weerstation/02.Bestanden/b_abend2", "w")
#Einde Abend Check

# Suppress BeautifulSoup warning messages
warnings.filterwarnings("ignore", category=UserWarning, module='bs4')
#Print datum en tijd tbv loggine
now= (datetime.datetime.now())
print (now,end="")
#Weet niet meer waar dit over ging.
#wegschrijven en verwijderen record bij normaal einde.
#file = open("/home/pi/Weerstation/02.Bestanden/b_col1", "a")
#file.write('Actief \n')
#file.close()


#1. Sorteren barometerdruk t.b.v. opozetten grafiek 
with open('/home/pi/Weerstation/02.Bestanden/b_pres02') as f:
    sorted_file = sorted(f)
with open('/home/pi/Weerstation/02.Bestanden/b_pres02-sort','w') as f:
    f.writelines(sorted_file)
    Hoog=sorted_file[-1]
    Laag=sorted_file[1]
    Hoog1=Hoog[:-3]
    Laag1=Laag[:-3]
    Hoog1=int(Hoog1)
    Laag1=int(Laag1)
  
    Hoog1=Hoog1+5
    Laag1=Laag1-5
    #print (Hoog1)
    #print (Laag1)
file = open("/home/pi/Weerstation/02.Bestanden/b_flag_barometer", "w")
file.write('luchtdruk')
file.close()
y=0
row = []
crimefile = open('/home/pi/Weerstation/02.Bestanden/b_pres02', 'r')
for line in crimefile.readlines():
    y=y+1
    row.append([line])
    for i in line.split(","):
        row[-1].append(i)
x = [datetime.datetime.now() + datetime.timedelta(hours=i) for i in range(y)]
color='white'
plt.rcParams['axes.facecolor']=(color) 
plt.figure(figsize=(3,2))
plt.yticks(fontsize=6)
plt.xticks(fontsize=6)
plt.xticks([])
plt.ylabel('Luchtdruk',fontsize=6)
plt.xlabel('Afgelopen 6 uur',fontsize=6)
plt.tight_layout()
axes=plt.gca()
axes.set_ylim([(Laag1), (Hoog1)])
#axes.set_ylim([850, 1050])
#Limieten zijn gokje..
#print (x,row);
plt.plot(x,row)
plt.savefig('/home/pi/Weerstation/05.Screen/b_barometer.png',transparant=True,facecolor=(color))
os.remove('/home/pi/Weerstation/02.Bestanden/b_flag_barometer')
marker='-'
now= (datetime.datetime.now())
now=str(now)

# 2. Uitvragen weeralarm
browser = RoboBrowser(history=True,max_age=0)
browser.open('http://arduino.reshift.nl/weeralarm.php?regio=zuid-holland',verify=False)
src = str(browser.parsed())
if (src.find("green") !=-1):
    result='green'
elif (src.find("yellow") !=-1):
    result='yellow'
elif (src.find("orange") !=-1):
    result='orange'
elif (src.find("red") !=-1):
    result='red'
file = open("/home/pi/Weerstation/02.Bestanden/b_weeralarm", "w")
file.write(result)
file.close()
print ("# Weeralarm",result,end="")
if result == 'green' :
                shutil.copyfile('/home/pi/Weerstation/05.Screen/b_groen.png', '/home/pi/Weerstation/05.Screen/b_weera_indicator.png')
if result == 'yellow' :
                shutil.copyfile('/home/pi/Weerstation/05.Screen/b_geel.png', '/home/pi/Weerstation/05.Screen/b_weera_indicator.png')
if result == 'orange' :
                shutil.copyfile('/home/pi/Weerstation/05.Screen/b_oranje.png', '/home/pi/Weerstation/05.Screen/b_weera_indicator.png')
if result == 'red' :
                shutil.copyfile('/home/pi/Weerstation/05.Screen/b_rood.png', '/home/pi/Weerstation/05.Screen/b_weera_indicator.png')

### 3. Uitvragen windrichting
### OOk hier de boel uitgecommentariseerd vanwege niet werken ZVN
###
##browser = RoboBrowser(history=True,max_age=0)
##browser.open('https://weer.zvnoordwijk.nl/index.htm', verify=False)
##src = str(browser.parsed())
###print (src)
##start='Windrichting'
##x=src.find(start)
##z=x+57
##y=(src[x:z])
#### Nu in de y string het graden symbool eruithalen en 5 pos naar rechts selecteren
##d=y.find('°')
##j=(y[d+1:50])
####nu strippen
#### Fout... windrichting lengte varieert van 1 tot 3 posities hoe filteren we dat eruit NM<
##strip1 = j.replace("</td>","")
##strip1 = strip1.replace("</td","")
##strip2=(strip1.strip())
##file = open("/home/pi/Weerstation/02.Bestanden/b_windr_roos", "w")
##file.write(strip2)
##file.close()
##print ("# Windrichting", strip2,end="")
##
##
### 3. Uitvragen windkracht
### Aangepast op 2-7-23 omdat de ZVN site het al heel lang niet meer doet.
### Oude zooi is gemarkeerd zodat je eenvoudig terug kan.
###
### Aangepast 30-04-2021 Windkracht toegevoegd.
### String afpellen van pos 0 tot pos waarop F staat
### Dan hou je een getal over bestaande uit 1 of 2 posities
### Verwijder dan </td>.
##start ='F'
##x=src.find(start)
###print (x)
##z=x+16
##y=(src[x:z])
###print (y)
#### Verwijderen Beaufort F + </td>
##strip1 = y.replace("</td>","")
##strip2 = strip1.replace("<td>","")
##strip3 = strip2.replace("F","")
##strip4 = strip3.strip()
##file = open("/home/pi/Weerstation/02.Bestanden/b_windk", "w")
##file.write(strip4)
##file.close()
##print ("# Windkracht",strip4,end="")
##
##import requests
##from bs4 import BeautifulSoup
##
### Functie om knopen om te rekenen naar Beaufort
##def knopen_naar_beaufort(knopen):
##    if knopen < 1:
##        return 0  # Windstil
##    elif knopen < 6:
##        return 1  # Zwak
##    elif knopen < 11:
##        return 2  # Zwak
##    elif knopen < 16:
##        return 3  # Matig
##    elif knopen < 21:
##        return 4  # Matig
##    elif knopen < 27:
##        return 5  # Vrij krachtig
##    elif knopen < 33:
##        return 6  # Krachtig
##    elif knopen < 40:
##        return 7  # Hard
##    elif knopen < 47:
##        return 8  # Stormachtig
##    else:
##        return 9  # Storm
##
### URL van de website
##url = "http://weer.zvnoordwijk.nl"
##
### Verzoek sturen naar de website
##response = requests.get(url)
##
### Controleer of het verzoek succesvol was
##if response.status_code == 200:
##    # BeautifulSoup gebruiken om de HTML te parseren
##    soup = BeautifulSoup(response.text, 'html.parser')
##
##    # Zoek naar de rij met de klasse 'td_wind_data'
##    wind_data_row = soup.find('tr', class_='td_wind_data')
##    if wind_data_row:
##        # Zoek naar alle <td> elementen in deze rij
##        td_elements = wind_data_row.find_all('td')
##        if len(td_elements) >= 2:
##            # Haal de tekst op uit de tweede <td> (Windsnelheid ( vlaag))
##            windsnelheid_value = td_elements[1].text.strip()
##
##            # Verwijder de eenheid 'kts' en converteer naar float
##            windsnelheid_knopen = float(windsnelheid_value.replace('kts', '').replace('&nbsp;', '') .replace (",",".").strip())
##
##            # Omrekenen naar Beaufort
##            beaufort = knopen_naar_beaufort(windsnelheid_knopen)
##
##            # Wegschrijven naar bestand
##            with open('/home/pi/Weerstation/02.Bestanden/b_vlaag.txt', 'w') as file:
##                file.write(str(beaufort))
##            print("Windkracht omgezet naar Beaufort:")
##            print (beaufort)
##        else:
##            print("Niet genoeg <td> elementen gevonden in de rij.")
##    else:
##        print("Rij met klasse 'td_wind_data' niet gevonden op de pagina.")
##else:
##    print("Fout bij het ophalen van de pagina. Status code:")
##    print (response.status_code)
####
##
##### 4. Temperatuur strand
##start ='<td>Temperatuur</td>'
##x=src.find(start)
##z=x+34
##y=(src[x:z])
#### Verwijderen Temperatuur
##strip1 = y.replace("<td>Temperatuur</td>","")
##strip2 = strip1.replace("<td>","")
##strip3 = strip2.replace("°","")
##strip4=(strip3.strip())
##file = open("/home/pi/Weerstation/02.Bestanden/b_temp01", "w")
##file.write(strip4)
##file.close()
##print ("# Temp Strand", strip4)
##
##
##
##### 5. Gevoelstemperatuur
#####Oude zooi van de ZVN
##start ='Gevoelstemperatuur'
##x=src.find(start) #Startpositie string
##z=x+45
##y=(src[x:z])
#### Y= gevulde primaire string
#### Verwijderen Temperatuur
##strip1 = y.replace("Gevoelstemperatuur</td>","")
##strip2 = strip1.replace("<td>","")
##strip3 = strip2.replace("°C</td>","")
##strip4=(strip3.strip())
##file = open("/home/pi/Weerstation/02.Bestanden/b_tempgevoel", "w")
##file.write(strip4)
##file.close()
##print ("# Temp Gevoel", strip4,end="")
###
# 6. Getijden
from datetime import *
import time
import datetime
import re
import os
import csv
import time
import shutil
import werkzeug
werkzeug.cached_property = werkzeug.utils.cached_property
from robobrowser import RoboBrowser
## Begin getijden
# Aangepast op 25-02-2021 vanwege het feit dat de ZVN onjuiste waarde geeft.##
# Aangepast op 5-12-2021 vanwege het feit dat de getijden weer op de site staan
# Aangepast op 12-5-2022, ZVN houdt zijn waterstanden niet bij, nu via een andere site opgevraagd
browser = RoboBrowser(history=True,max_age=0,)
browser.open('https://www.waar-je-zwemmen.nl/europa/nederland/katwijk-aan-zee/tides.html',verify=False)
src = str(browser.parsed())
#print (src)
start ='<h3>Het volgende getij in Katwijk aan Zee zal'
end = 'Getijhoogte'
result = re.search('%s(.*)%s' % (start, end), src).group(1)
result = result.replace(" ",",")
result = result.replace("b>","")
result = result.replace("<",",")

file = open("/home/pi/Weerstation/02.Bestanden/b_getij.csv", "w")
file.write(result)
file.close()
#print (result)

with open ('/home/pi/Weerstation/02.Bestanden/b_getij.csv') as csvfile :
    readCSV = csv.reader(csvfile, delimiter=',')
    for row in readCSV:
        #eerste meeting
        temp00 = (row[1])  # of hoog of laag
       
        temp01 = (row[21])  # eerstvolgende tijdstip
# 11-6-22 aanpassing gedaan omdat tijdstip getij verspringt (?) van pos 21 naar 22.
##        print (temp01)
##        print ('21')
##        print ('---')
        testpos=(temp01.find(':'))
        #print ('testpos')
       # print (testpos)
        if testpos != 2:
            temp01 = (row[22])  # eerstvolgende tijdstip
##            print (temp01)
##            print ('22')
            
file = open("/home/pi/Weerstation/02.Bestanden/b_getij_hooglaag", "w")
file.write(temp00)
file.close()
print ('## Getij ', temp00,end="")
file = open("/home/pi/Weerstation/02.Bestanden/b_getij_tijdstip", "w")
file.write(temp01)
print ('## Getij tijd ', temp01,)
file.close()

file = open("/home/pi/Weerstation/02.Bestanden/b_flag_getijden", "w")
file.write('getijden')
file.close()

if temp00 == 'hoogtij':
    shutil.copyfile('/home/pi/Weerstation/05.Screen/vloed1.png', '/home/pi/Weerstation/05.Screen/b_getij_indicator.png')
if temp00 == 'laagtij':
    shutil.copyfile('/home/pi/Weerstation/05.Screen/eb1.png', '/home/pi/Weerstation/05.Screen/b_getij_indicator.png')
os.remove('/home/pi/Weerstation/02.Bestanden/b_flag_getijden')
##            # Copy actie tbv synchonisatie in Screen.py
#Einde Getijden


os.remove("/home/pi/Weerstation/02.Bestanden/b_abend2")
path = '/home/pi/Weerstation/05.Screen/b_abend2'
check_file2 = os.path.isfile(path)
if check_file2 == True:
    os.remove("/home/pi/Weerstation/05.Screen/b_abend2")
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

    with open(BASE + "b_tempgevoel", "w") as f:
        f.write(str(round(gevoel, 1)))

    with open(BASE + "b_windk", "w") as f:
        f.write(str(beaufort))

    with open(BASE + "b_windr_roos", "w") as f:
        f.write(wind_direction_text)

except Exception as e:
    print("Fout bij ophalen of verwerken: {}".format(e))

##import subprocess
##
### Start een ander script (bijvoorbeeld 'ander_script.py')
##subprocess.call(["python3", "/home/pi/Weerstation/03.Batch/p_collector4.py"])
    
    
