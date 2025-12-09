# -*- coding: utf-8 -*-
from tkinter import *
import tkinter as tk
import datetime
import time


def update_image():
        global tkimg1
        tkimg1 = PhotoImage(file='/home/pi/Weerstation/02.Bestanden/b_grafiek.png')
        label.config( image = tkimg1)
        print ("Update image")
        label.after(3000, update_image)

root = tk.Tk()
print("++")
tkimg1 = PhotoImage(file='/home/pi/Weerstation/02.Bestanden/b_grafiek.png')
label =  Label(root, image=tkimg1)
label.place(x=10, y=200)
update_image
root.after(3000, update_image)


def readSensor():
    root.after(2000, readSensor)
    print ("looppp")
    # Uitlezen e presenteren temperatuur sensor 1 (Binnen)
    
root.after(2000, readSensor)

root.mainloop()
