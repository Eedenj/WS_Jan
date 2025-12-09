import csv
import panda as pd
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
browser = RoboBrowser(history=True,max_age=0)
browser.open('https://weer.zvnoordwijk.nl/weerblok.php',verify=False)
src = str(browser.parsed())
start ='Waterstanden'
end = '<li>Buiten temperatuur'
result = re.search('%s(.*)%s' % (start, end), src).group(1)
result = result.replace(" ",",")
result = result.replace("&nsbp;","")
result = result.replace("<b>","")
result = result.replace("<br/>","")
result = result.replace("</b>","")
result = result.replace("</li>","")
result = result.replace(",,",",")
# Verwijderen non printable characters
new_str=",van,<b>,Vrijdag,,17,December,2021,</b></li>,,<b>,Vrijdag,,17,December,2021,</b>,,<b>,,,,02:13,,HW,,110,cm,,,,10:26,,LW,,-54,cm<br/>        ,,,14:29,,HW,,103,cm,,,,22:12,,LW,,-56,cm</b>,,<br/>,,<br/>,,<br/>,,"
new_val = result.encode("ascii", "ignore")
file = open("/home/pi/Weerstation/02.Bestanden/b_getij", "w")
file.write(result)
file.close()

