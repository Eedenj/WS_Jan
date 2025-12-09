#!/usr/bin/python3

from ABE_ADCPi import ADCPi
from ABE_helpers import ABEHelpers
import time
import os
import Tkinter
import tkMessageBox
from Tkinter import *
import sys

i2c_helper = ABEHelpers()
bus = i2c_helper.get_smbus()
adc = ADCPi(bus, 0x68, 0x69, 12)

root = Tk()
root.geometry('1024x700+0+0')
root.title('Weerstation')
root.configure(background='red')
H = 10

Weerstation = Label( root, text='Weerstation', fg='black', bg='red', font='Impact 20')
Weerstation.pack()
    
def update():    
    if H > 1:
        var1.set("Temperatuur binnen: %02f" % (adc.read_voltage(1)*15-25))
        var2.set("Temperatuur buiten hoog: %02f" % (adc.read_voltage(2)*15-35))
        var3.set("Temperatuur buiten laag: %02f" % (adc.read_voltage(3)*15-35))
        var4.set("Vochtigheid: %02f" % (adc.read_voltage(4)*25-25))
        var5.set("Zonnensterkte: %02f" % (adc.read_voltage(5)*25-25))
        var6.set("Neerslag: %02f" % (adc.read_voltage(6)*2.5-2.5))
    root.after(5000, update)
        
var1 = StringVar()
        
label1 = Label(root, textvariable=var1, width=40)
label1.pack()
    
    
var2 = StringVar()
        
label2 = Label(root, textvariable=var2, width=40)
label2.pack()
    
    
var3 = StringVar()
        
label3 = Label(root, textvariable=var3, width=40)
label3.pack()
    
    
var4 = StringVar()
        
label4 = Label(root, textvariable=var4, width=40)
label4.pack()
    
    
var5 = StringVar()
        
label5 = Label(root, textvariable=var5, width=40)
label5.pack()
    
    
var6 = StringVar()
        
label6 = Label(root, textvariable=var6, width=40)
label6.pack()
 

root.after(5000, update)


root.mainloop()
