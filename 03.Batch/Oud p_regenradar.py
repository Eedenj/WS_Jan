
# Import modules

import urllib.request
import csv
import os
import time

import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import datetime
from matplotlib.dates import DateFormatter
kleur=0

## #Opvragen gegevens even uitgezet tbv ontwkkeling
url = 'http://cdn.buienalarm.nl/app/forecast.php?y=416&x=316'
response = urllib.request.urlopen(url)
data = response.read()      # a `bytes` object
result = data.decode('utf-8') # a `str`; th
file = open("/home/pi/Weerstation/02.Bestanden/b_br-raw", "w")
result = result.replace(" ","")
result = result.replace("F","")
file.write(result)
file.close()

# Omvang van string bepalen. Begin en eindposities
file = open("/home/pi/Weerstation/02.Bestanden/b_br-raw", "r")
result = file.readline()
haakje1 = result.find("[")
haakje2 = result.find("]")
haakje1=haakje1+1
strlengte=haakje2-haakje1
nettostr=(result[haakje1 :haakje2])

#
# Tussenstap om goed met CSV te kunnen werken
file=open("/home/pi/Weerstation/02.Bestanden/b.br-inbetween" ,"w")
file.write(nettostr)
file.close()
# Uitlezen string
y= []
now= (datetime.datetime.now())
print (now,end="")
with open ("/home/pi/Weerstation/02.Bestanden/b.br-inbetween" ,"r") as nettostr:

    Rnettostr=csv.reader(nettostr)
    col=0
    for row in Rnettostr:
        while col <25:
            x= (row[col])
            x=int(x)
            yy=10**((x-109)/32)
            if yy != 0.0003924189758484536:
                #Omrekenen naar milimeters
                #neerslag=10**((waarde-109)/32)
               
                y.append(yy)
            else:
                yy=0.0
                y.append(yy)
            kleur=kleur+yy
            print (yy, end='')
            col=col+1



x = [datetime.datetime.now() + datetime.timedelta(hours=2*i/float(len(y))) for i in range(len(y))]
#if kleur==0:
#    color='yellow'
#else:
#    color='salmon'
#
# kleur = 2.6 voor testdoeleinden
if kleur==0:
    color='yellow' #Geen neerslag
if kleur > 0 and kleur < 0.25:
    color='green'  #Lichte neesrlag
if kleur > 0.25 and kleur < 1:
    color='salmon' # Gemiddelde neerslag
if kleur > 1 and kleur < 2.5:
    color='orange'
if kleur > 2.5:
    color='red'
print (color)
    
file = open("/home/pi/Weerstation/02.Bestanden/b_flag_regen", "w")
file.write('regen')
file.close()
# plot
plt.rcParams['axes.facecolor']=(color)

form=DateFormatter('%H:%M')

plt.figure(figsize=(3,2))
plt.xticks(rotation=90, fontsize=6)
plt.yticks(fontsize=6)
plt.ylabel('Neerslag mm/h',fontsize=6)
plt.tight_layout()

plt.gcf().axes[0].xaxis.set_major_formatter(form)
axes=plt.gca()
axes.set_ylim([0,6])
plt.plot(x,y)
plt.savefig('/home/pi/Weerstation/05.Screen/b_regenradar.png',transparant=True,facecolor=(color))
file.close()
os.remove('/home/pi/Weerstation/02.Bestanden/b_flag_regen')





