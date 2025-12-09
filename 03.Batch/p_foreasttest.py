#!/usr/bin/python3
# Deze module zorgt voor:
## Test automatisch transfer
# 1. Forecast
# 2. Zeewater Temperatuur
# 3. Maanleeftijd
# 4. Maanstand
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
#x=x+1
z=x+100 # vergroten als de tekst niet meer past.
#bovenstaand bepaalt de lengte van het veld. Kijk even aan.
y=(src[x:z])
einde = "</div><div style="
w=src.find(einde)
q=(src[x:w])
file = open("/home/pi/Weerstation/02.Bestanden/ffb_forecast", "w")
file.write(q)
file.close()
##strip1 = y.replace("b>","")
##strip1 = strip1.replace("</b>","")
strip1 = q.replace("<b>Verwachting vandaag: </b>","")
print (strip1)
##strip1 = strip1.replace("p>","")
##strip1 = strip1.replace("/p>","")
##strip1 = strip1.replace("hr/>","")
##strip1 = strip1.replace("<","")
##strip1 = strip1.replace("/","")
##strip1 = strip1.replace("div","")
##strip1 = strip1.replace("Verwachting vandaag:  ","")
##zoek=strip1.find ('<p>')
##strip2=(strip1[:zoek])
file = open("/home/pi/Weerstation/02.Bestanden/b_forecast", "w")
file.write(strip1)
file.close()
print ("# Forecast",strip1,end="")
