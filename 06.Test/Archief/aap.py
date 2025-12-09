# -*- coding: utf-8 -*-
from tkinter import *
import tkinter as tk
import datetime
import time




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


def windchange():
        # Stel vast of wind uit andere hoek komt en pas filenaam aan
        global richting
        file=open("/home/pi/Weerstation/02.Bestanden/b_windr_roos", "r")
        richting= file.readline()
        file.close()
        richting = (richting.lower())+ "_windroos.png"
       # label.config(richting)
        if richting ==i_richting:
           print ("geen actie")
        else:
           print ("actie")
           windinit()
        root.after(2000, windchange)
      

windinit()
windchange()
root = tk.Tk()         
                
        
        
       
        
        
        
     


img=PhotoImage(file=(richting))
label=Label(root,image=img)
label.pack()
root.after(12000,windchange)
root.mainloop()
