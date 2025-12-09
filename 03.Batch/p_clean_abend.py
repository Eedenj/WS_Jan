#/usr/bin//env python
# 30-11-24 kijkt eens per uur naar de baned file en haalt deze weg.
# Dit omdat er bij uitval internet een melding wordt gegenereerd op het scherm
# die geen gevolg is van het uitvragen van websites.
# Elke uur worden de abends bestanden weggegaald maar blijven terugkomen als er iets mis gaat
# met het uitvragen van sites.
from tkinter import *
import datetime
from datetime import datetime
import os.path
import time
from os.path import getmtime


path = '/home/pi/Weerstation/05.Screen/b_abend2'
check_file = os.path.isfile(path)
print(" Geen Abend 2 gevonden")
if check_file == True:
    print ("Abend 2 gevonden")
    os.remove ("/home/pi/Weerstation/05.Screen/b_abend2")

path = '/home/pi/Weerstation/05.Screen/b_abend3'
check_file = os.path.isfile(path)
print(" Geen Abend 3 gevonden")
if check_file == True:
    print ("Abend 3 gevonden")
    os.remove ("/home/pi/Weerstation/05.Screen/b_abend3")


