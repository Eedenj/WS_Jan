# -*- coding: utf-8 -*-
from tkinter import *
import tkinter as tk
import datetime
import time
from pathlib import Path
xfile=Path('vraag')


def update_image():
        if xfile.exists():
                global tkimg1
                time.sleep(1)
                tkimg1 = PhotoImage(file='/home/pi/Weerstation/06.Test/windroos.png')
                label.config( image = tkimg1)
              #  label.after(3000, update_image)
              
                print ('wacht')
                time.sleep(2)
        else:      
                print ('bestaat niet')
        label.after(3000, update_image)                
root = tk.Tk()

tkimg1 = PhotoImage(file='/home/pi/Weerstation/06.Test/windroos.png')
label =  Label(root, image=tkimg1)
label.place(x=10, y=10)
print ('test')
root.after(3000, update_image)

### Horizontaal x Links
windk = StringVar()

koptemp = StringVar()
koptemp.set('8')
koptemp = Label(root, fg="red", textvariable=koptemp, font=("Helvetica", 12,))
koptemp.place(x=87, y=75)

#print (windk.get())		


# Benodigde minimale variabelen

temperature_1 = StringVar()
humidity_1 = StringVar()
temperature_8 = StringVar()
humidity_8 = StringVar()
temperature_0 = StringVar()
windr = StringVar()
#windk = StringVar()
getij1 = StringVar()
getij2 = StringVar()
temp01_max = StringVar()
temp01_min = StringVar()
temp08_max = StringVar()
press_max= StringVar()
press_min= StringVar()
temp08_min = StringVar()









    
root.attributes("-fullscreen",False)
root.bind("<1>",exit)

def exit():
	root.quit()

def readSensor():
    root.after(2000, readSensor)
    # Uitlezen e presenteren temperatuur sensor 1 (Binnen)
    name = 0
    file = open("/home/pi/Weerstation/02.Bestanden/b_temp01", "r")
    name = file.readline()
    file.close()
    temp = str(name)
    temperature_1.set(temp+" °C")
     # Uitlezen e presenteren luchtvochtigheid sensor 1 (Binnen)
    name = 0
    file = open("/home/pi/Weerstation/02.Bestanden/b_hum01", "r")
    name = file.readline()
    file.close()
    hum = str(name)
    humidity_1.set(hum+"  %")
     # Uitlezen e presenteren temperatuur sensor 8 (Buiten)
    name = 0
    file = open("/home/pi/Weerstation/02.Bestanden/b_temp08", "r")
    name = file.readline()
    file.close()
    temp = str(name)
    temperature_8.set(temp+" °C")
     # Uitlezen e presenteren luchtvochtigheid sensor 8 (Buiten)
    name = 0
    file = open("/home/pi/Weerstation/02.Bestanden/b_hum08", "r")
    name = file.readline()
    file.close()
    hum = str(name)
    humidity_8.set(hum+"  %")

    # Uitlezen e presenteren windrichting (Roos)
    name = 0
    file = open("/home/pi/Weerstation/02.Bestanden/b_windr_roos", "r")
    name = file.readline()
    file.close()
    windrr = str(name)
    windr.set(windrr+"   ")

    # Uitlezen e presenteren windkracht
    name = 0
    file = open("/home/pi/Weerstation/02.Bestanden/b_windk", "r")
    name = file.readline()
    file.close()
    windk = str(name)
    
   # windk.set(windkk+"  Bft")

    # Uitlezen e presenteren temperatuur sensor 00 (Boven)
    name = 0
    file = open("/home/pi/Weerstation/02.Bestanden/b_temp00", "r")
    name = file.readline()
    file.close()
    temp = str(name)
    temperature_0.set(temp+" °C")

    # Uitlezen e presenteren getij (eerste van etmaal)
    name = 0
    file = open("/home/pi/Weerstation/02.Bestanden/b_getij1", "r")
    name = file.readline()
    file.close()
    getij11 = str(name)
    getij1.set(getij11+" ")

    # Uitlezen e presenteren getij (eerste van etmaal)
    name = 0
    file = open("/home/pi/Weerstation/02.Bestanden/b_getij2", "r")
    name = file.readline()
    file.close()
    getij21 = str(name)
    getij2.set(getij21+" ")

     # Uitlezen e presenteren Hoogste temperatuur binnen
    name = 0
    file = open("/home/pi/Weerstation/02.Bestanden/b_temp01_max", "r")
    name = file.readline()
    file.close()
    temp01_maxw = str(name)
    temp01_max.set(temp01_maxw+" °C")

    # Uitlezen e presenteren Laagste temperatuur binnen
    name = 0
    file = open("/home/pi/Weerstation/02.Bestanden/b_temp01_min", "r")
    name = file.readline()
    file.close()
    temp01_minw = str(name)
    temp01_min.set(temp01_minw+" °C")

    # Uitlezen e presenteren Hoogste temperatuur buiten
    name = 0
    file = open("/home/pi/Weerstation/02.Bestanden/b_temp08_max", "r")
    name = file.readline()
    file.close()
    temp08_maxw = str(name)
    temp08_max.set(temp08_maxw+" °C")

    # Uitlezen e presenteren Laagste temperatuur buiten
    name = 0
    file = open("/home/pi/Weerstation/02.Bestanden/b_temp08_min", "r")
    name = file.readline()
    file.close()
    temp08_minw = str(name)
    temp08_min.set(temp08_minw+" °C")

    # Uitlezen e presenteren hoogste luchtdruk
    name = 0
    file = open("/home/pi/Weerstation/02.Bestanden/b_press00_max_def", "r")
    name = file.readline()
    file.close()
    press_max1=str(name)
    press_max.set(press_max1+" ")
    

    # Uitlezen e presenteren laagste luchtdruk
    name = 0
    file = open("/home/pi/Weerstation/02.Bestanden/b_press00_min_def", "r")
    name = file.readline()
    file.close()
    press_min1=str(name)
    press_min.set(press_min1+" ")
   
   
##    #im = Image.open('1.png')
##    tkimg1 = PhotoImage(file='1.png')
##    label =  Label(root, image=tkimg1)   
##    label.pack()
    

    
    

    #Actuele tijd
    #tijdstempel = StringVar()
    #tijdstempel.set(time.strftime("%X"))
    #tijdstempel = Label(root, fg="blue", textvariable=tijdstempel, font=("Helvetica", 10, ))
    #tijdstempel.place(x=600, y=250)
    

    

 

   
#root.after(1000, update_image)
    
root.after(2000, readSensor)

root.mainloop()
