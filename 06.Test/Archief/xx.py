# -*- coding: utf-8 -*-
from tkinter import *
import tkinter as tk
import datetime
import time
global richting
richting ='xx'
def windinit():
        # Stel vast of de wind is gedraaid.
        # Bepaal wat de hoek is
        # Vertaal de hoek naar een filename.
        global i_richting
        file=open("/home/pi/Weerstation/02.Bestanden/b_windr_roos", "r")
        i_richting= file.readline()
        file.close()
        i_richting = (i_richting.lower())+ "_windroos.png"
        # Windrichting is bekend #
        root.after(2000,windchange)
        
def windchange():
    print ("update")
    richting ='ll'
    i_richting=richting
    global i_richting
    file=open("/home/pi/Weerstation/02.Bestanden/b_windr_roos", "r")
    richting= file.readline()
    file.close()
    richting = (richting.lower())+ "_windroos.png"
    print (richting)
    print (i_richting)
    if richting ==i_richting:
       print ("geen actie")
    else:
        print ("actie")
    windinit()
    img=PhotoImage(file=(richting))
    label=Label(root,image=img)
    label.pack()
    root.after(2000, windchange)
    

root = tk.Tk()         

root.after(2000,windinit)
root.mainloop()
