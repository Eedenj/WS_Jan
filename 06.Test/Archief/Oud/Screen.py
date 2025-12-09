# -*- coding: utf-8 -*-
from tkinter import *
import tkinter as tk
import datetime
import time
import PIL

#import Adafruit_DHT as dht
#import threading
#import tkFont
#import ImageTk
#import RPi.GPIO as GPIO

#GPIO.setmode(GPIO.BOARD)
#GPIO.setup(40, GPIO.OUT)
#GPIO.output(40, GPIO.HIGH)


def update_image():
        global tkimg1
        tkimg1 = PhotoImage(file="/home/pi/Weerstation/06.Test/windroos.jpg")
        label.config( image = tkimg1)
        label.after(3000, update_image)

root = tk.Tk()

##tkimg1 = PhotoImage(file='/home/pi/Weerstation/02.Bestanden/b_grafiek.png')
##label =  Label(root, image=tkimg1)
##label.place(x=10, y=200)
##root.after(3000, update_image)

photo=PhotoImage(file="/home/pi/Weerstation/06.Test/windroos.jpg")
label=Label(root,image=photo)
label.place(x=10, y=1)
root.after(3000, update_image)		

# Temperatuur en Luchtvochtiheid binnen


temperature_1 = StringVar()
temperature_1.set("----"+" °C")		
humidity_1 = StringVar()
humidity_1.set("----"+" %")

# Horizontaal x Links
koptemp = StringVar()
koptemp.set("Wind")
koptemp = Label(root, fg="blue", textvariable=koptemp, font=("Helvetica", 10,))
koptemp.place(x=10, y=10)

koptemp = StringVar()
koptemp.set("Direction:")
koptemp = Label(root, fg="blue", textvariable=koptemp, font=("Helvetica", 10,))
koptemp.place(x=10, y=30)

koptemp = StringVar()
koptemp.set("Force:")
koptemp = Label(root, fg="blue", textvariable=koptemp, font=("Helvetica", 10,))
koptemp.place(x=10, y=50)

koptemp = StringVar()
koptemp.set("Tides:")
koptemp = Label(root, fg="blue", textvariable=koptemp, font=("Helvetica", 10,))
koptemp.place(x=10, y=90)

koptemp = StringVar()
koptemp.set("Tides 1:")
koptemp = Label(root, fg="blue", textvariable=koptemp, font=("Helvetica", 10,))
koptemp.place(x=10, y=110)

koptemp = StringVar()
koptemp.set("Tides 2:")
koptemp = Label(root, fg="blue", textvariable=koptemp, font=("Helvetica", 10,))
koptemp.place(x=10, y=130)



# Horizontaal x as Rechts
koptemp = StringVar()
koptemp.set("In")
koptemp = Label(root, fg="blue", textvariable=koptemp, font=("Helvetica", 10,))
koptemp.place(x=450, y=10)

koptemp = StringVar()
koptemp.set("Out")
koptemp = Label(root, fg="blue", textvariable=koptemp, font=("Helvetica", 10,))
koptemp.place(x=500, y=10)

koptemp = StringVar()
koptemp.set("Study")
koptemp = Label(root, fg="blue", textvariable=koptemp, font=("Helvetica", 10,))
koptemp.place(x=550, y=10)

##koptemp = StringVar()
##koptemp.set("Max")
##koptemp = Label(root, fg="blue", textvariable=koptemp, font=("Helvetica", 10,))
##koptemp.place(x=450, y=110)
##
##koptemp = StringVar()
##koptemp.set("Min")
##koptemp = Label(root, fg="blue", textvariable=koptemp, font=("Helvetica", 10,))
##koptemp.place(x=500, y=110)


# Verticaal y as Rechts
koptemp = StringVar()
koptemp.set("Temperature:")
koptemp = Label(root, fg="blue", textvariable=koptemp, font=("Helvetica", 10,))
koptemp.place(x=350, y=30)

koptemp = StringVar()
koptemp.set("Maximum:")
koptemp = Label(root, fg="blue", textvariable=koptemp, font=("Helvetica", 10,))
koptemp.place(x=350, y=50)

koptemp = StringVar()
koptemp.set("Minimum:")
koptemp = Label(root, fg="blue", textvariable=koptemp, font=("Helvetica", 10,))
koptemp.place(x=350, y=70)

koptemp = StringVar()
koptemp.set("Humidity:")
koptemp = Label(root, fg="blue", textvariable=koptemp, font=("Helvetica", 10,))
koptemp.place(x=350, y=90)

koptemp = StringVar()
koptemp.set("Pressure Max:")
koptemp = Label(root, fg="blue", textvariable=koptemp, font=("Helvetica", 10,))
koptemp.place(x=350, y=110)

koptemp = StringVar()
koptemp.set("Pressure Min:")
koptemp = Label(root, fg="blue", textvariable=koptemp, font=("Helvetica", 10,))
koptemp.place(x=350, y=130)
# Invullen van de gevonden waarden


temperatureLabel_1 = Label(root, fg="blue", textvariable=temperature_1, font=("Helvetica", 10,))
temperatureLabel_1.place(x=450, y=30)

humidityLabel_1 = Label(root, fg="blue", textvariable=humidity_1, font=("Helvetica", 10,))
humidityLabel_1.place(x=450, y=90)

# Temperatuur en Luchtvochtiheid buiten
temperature_8 = StringVar()
temperature_8.set("----"+" °C")		

humidity_8 = StringVar()
humidity_8.set("----"+" %")		


temperatureLabel_8 = Label(root, fg="blue", textvariable=temperature_8, font=("Helvetica", 10,))
temperatureLabel_8.place(x=500, y=30)

humidityLabel_8 = Label(root, fg="blue", textvariable=humidity_8, font=("Helvetica", 10,))
humidityLabel_8.place(x=500, y=90)

### Temperatuur Boven
temperature_0 = StringVar()
temperature_0.set("----"+" °C")		
koptekst_temperature_0 = StringVar()
koptekst_temperature_0.set("Boven")
koptekst_locatie = Label(root, fg="blue", background="#00dbde", textvariable=koptekst_temperature_0, font=("Helvetica", 12,))

temperatureLabel_0 = Label(root, fg="blue", textvariable=temperature_0, font=("Helvetica", 10,))
temperatureLabel_0.place(x=550, y=30)


# Windrichting
windr = StringVar()
windr.set("----"+" °C")		
koptekst_windr = StringVar()

windrLabel_1 = Label(root, fg="blue", textvariable=windr, font=("Helvetica", 10,))
windrLabel_1.place(x=95, y=30)

# Windkracht
windk = StringVar()
windk.set("----"+" °C")		


windkLabel_1 = Label(root, fg="blue", textvariable=windk, font=("Helvetica", 10))
windkLabel_1.place(x=95, y=50)

# Getij 1
getij1 = StringVar()
getij1.set("----")		
koptekst_getij1 = StringVar()
getij1Label_1 = Label(root, fg="blue",  textvariable=getij1, font=("Helvetica", 10,))
getij1Label_1.place(x=95, y=110)

# Getij 2
getij2 = StringVar()
getij2.set("----")		
getij2Label_2 = Label(root, fg="blue", textvariable=getij2, font=("Helvetica", 10,))
getij2Label_2.place(x=95, y=130)

# Max temperatuur Binnen
temp01_max = StringVar()
temp01_max.set("----"+" °C")
koptekst_temp01_max = StringVar()
getij1Label_2 = Label(root, fg="blue", textvariable=temp01_max, font=("Helvetica", 10,))
getij1Label_2.place(x=450, y=50)

# Min temperatuur Buiten
temp01_min = StringVar()
temp01_min.set("----"+" °C")		
getij1Label_2 = Label(root, fg="blue",  textvariable=temp01_min, font=("Helvetica", 10,))
getij1Label_2.place(x=450, y=70)

# Max temperatuur Buiten
temp08_max = StringVar()
temp08_max.set("----"+" °C")
koptekst_temp08_max = StringVar()
getij1Label_2 = Label(root, fg="blue", textvariable=temp08_max, font=("Helvetica", 10,))
getij1Label_2.place(x=500, y=50)

#Max luchtdruk
press_max= StringVar()
press_max.set("----"+" °C")
getij1Label_2 = Label(root, fg="blue", textvariable=press_max, font=("Helvetica", 10,))
getij1Label_2.place(x=450, y=110)

#Min luchtdruk
press_min= StringVar()
getij1Label_2 = Label(root, fg="blue", textvariable=press_min, font=("Helvetica", 10,))
getij1Label_2.place(x=450, y=130)


# Min temperatuur Buiten
temp08_min = StringVar()
temp08_min.set("----"+" °C")		
getij1Label_2 = Label(root, fg="blue",  textvariable=temp08_min, font=("Helvetica", 10,))
getij1Label_2.place(x=500, y=70)

##print ("1")
##time.sleep(5)
##   #Plaatje
##def update_image():
##        global tkimg1
##        tkimg1 = PhotoImage(file='1.png')
##        label.config( image = tkimg1)
##        label.place(x=300, y=300)
##        label.after(1000, update_image)




##
##print ("2")
##time.sleep(5)
##
##photo=PhotoImage(file="/home/pi/Weerstation/1.png")
##label=Label.configure(root,image=photo)
##label.place(x=300, y=300)







    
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
    windkk = str(name)
    windk.set(windkk+"  Bft")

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
