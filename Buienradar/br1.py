
# Import modules
from xml.dom import minidom
import urllib.request
import csv
import matplotlib.pyplot as plt
from time import sleep
from random import shuffle
import datetime
from matplotlib.dates import DateFormatter
import matplotlib as mpl
mpl.rcParams['toolbar']='None'

#matplotlib.use("TkAgg")
#from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2TkAgg
#from matplotlib.figure import Figure


## #Opvragen gegevens even uitgezet tbv ontwkkeling
##url = 'http://cdn.buienalarm.nl/app/forecast.php?y=416&x=316'
##response = urllib.request.urlopen(url)
##data = response.read()      # a `bytes` object
##result = data.decode('utf-8') # a `str`; th
##file = open("b_br-raw", "w")
##result = result.replace(" ","")
##result = result.replace("F","")
##file.write(result)
##file.close()

# Omvang van string bepalen. Begin en eindposities
file = open("b_br-raw", "r")
result = file.readline()
haakje1 = result.find("[")
haakje2 = result.find("]")
haakje1=haakje1+1
strlengte=haakje2-haakje1
nettostr=(result[haakje1 :haakje2])

#
# Tussenstap om goed met CSV te kunnen werken
file=open("b.br-inbetween" ,"w")
file.write(nettostr)
file.close()
# Uitlezen string
y= []
with open ("b.br-inbetween" ,"r") as nettostr:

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
            print (yy)
            col=col+1



x = [datetime.datetime.now() + datetime.timedelta(hours=2*i/float(len(y))) for i in range(len(y))]

 
# plot
form=DateFormatter('%H:%M')
plt.bar(x,y)
plt.gcf().axes[0].xaxis.set_major_formatter(form)
axes=plt.gca()
axes.set_ylim([0,3])

plt.savefig('graph.png')
plt.show()





