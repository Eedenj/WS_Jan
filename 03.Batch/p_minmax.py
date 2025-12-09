#Bepalen curimale en minimale temperatuur (per 24 uur?)

# curimale temperatuur binnen
# Gemeten temperatuur wordt uitgelezen
import time
import datetime
#Print datum en tijd tbv loggine
now= (datetime.datetime.now())
print (now)
#luchtdruk
# 1. de actuele luchtdruk wordt in pres01 weggeschreven
# 2. vergelijking of er in press_00_max een hogere waarde staat
# 3. als dat zo is dan wordt de waarde uit pres01 in press00_max (of min) gezet
# 4. om de hogere waarde netjes weer te geven wordt de datum en tijd toegevoegd en in press00_max_def geschreven
# 5. b_press00_max(min_def wordt door screen.py uitgelezen en geprojecteerd op scherm

cur_01 = 0
wcur_01 =0
file = open("/home/pi/Weerstation/02.Bestanden/b_pres01", "r")
cur_01 = file.readline()
file.close()

wcur_01=float(cur_01)
today=time.strftime("%d-%m-%y %H:%M")

# hoogste luchtdruk wordt vergeleken
max_00 = 0
wmax_00 =0
file = open("/home/pi/Weerstation/02.Bestanden/b_press00_max", "r")
max_00 = file.readline()
file.close()
wmax_00=float(max_00)
if  wcur_01 > wmax_00:
    xcur_01=str(wcur_01)
    xcur_01=xcur_01+" " +today
    #print('Nieuwe maximale waarde gevonden HpA')
    file = open("/home/pi/Weerstation/02.Bestanden/b_press00_max", "w")
    file.write(cur_01)
    file.close()
    file = open("/home/pi/Weerstation/02.Bestanden/b_press00_max_def", "w")
    file.write(xcur_01)
    file.close()
    print ("# Niewe Maximale waarde gevonden",xcur_01);
#print ("Geen max bereikt")

# laagste luchtdruk wordt vergeleken
min_00 = 0
wmin_00 =0
file = open("/home/pi/Weerstation/02.Bestanden/b_press00_min", "r")
min_00 = file.readline()
file.close()
wmin_00=float(min_00)
if  wcur_01 < wmin_00:
    xcur_01=str(wcur_01)
    xcur_01=xcur_01+" " +today
    #print('Nieuwe minimale waarde gevonden HpA')
    file = open("/home/pi/Weerstation/02.Bestanden/b_press00_min", "w")
    file.write(cur_01)
    file.close()
    file = open("/home/pi/Weerstation/02.Bestanden/b_press00_min_def", "w")
    file.write(xcur_01)
    file.close()
    print ("# Nieuwe Minimale waarde",xcur_01);
#print ("Geen min bereikt")




