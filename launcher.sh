#!/bin/sh
sleep 5
# launcher.sh
XAUTHORITY=/home/pi/.Xauthority
DISPLAY=:0
cd /
cd /home/pi/Weerstation/05.Screen
/usr/bin/python3 Screen.py 
cd /
