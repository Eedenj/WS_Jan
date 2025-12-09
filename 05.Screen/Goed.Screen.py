#/usr/bin//env python
# 02-10-23 Aftesten abnornmaal einde uitgezet.
# Versie 0908 gemaakt. Onbegrijpelijk probleem met versies gehad.
# op 30-11-24 uiteindelijk gelukt
from tkinter import *
import datetime
from datetime import datetime
import os.path
import time
from os.path import getmtime


root = Tk()
root.config(cursor="none")
root.attributes("-fullscreen",True)

root.configure(bg='black')
bgkleur='black'


class Testi():
    def __init__(self):
        global i_richting
        global richting
        print ("init")
        
        self.changeImg()
        
    def close(self):
        root.withdraw()
        sys.exit
    root.bind("<Escape>",close)
    
    def changeImg(self):
        global i_richting
        global richting

        os.system('clear')
        
# Windrichting
        file=open("/home/pi/Weerstation/02.Bestanden/b_windr_roos", "r")
        i_richting= file.readline()
        file.close()
        i_richting = (i_richting.lower())+ "_windroos.png"
        self.canvas = Canvas(root, width = 800, height = 480)
        self.canvas.img = PhotoImage(file=(i_richting))
        self.canvas.label=Label(root, image=self.canvas.img)
        self.canvas.label.place(x=10, y=10)
        file=open("/home/pi/Weerstation/02.Bestanden/b_windr_roos", "r")
        richting= file.readline()
        file.close()
        richting = (richting.lower())+ "_windroos.png"
        if richting ==i_richting:
            dummy='x'
        else:
            # Windrichting is veranderd
            self.canvas.img = PhotoImage(file=(richting))
            self.canvas.label=Label(root, image=self.canvas.img)
            self.canvas.label.place(x=10, y=10)
            print (richting)
        i_richting=richting
        
# Windkracht
        file=open("/home/pi/Weerstation/02.Bestanden/b_windk", "r")
        windk= file.readline()
        file.close()
        self.canvas.label=Label (text=(windk),font=("Helvetica", 16,"bold"),fg='white' ,background='#9c9c9c',) 
        self.canvas.label.place(x=85, y=73)
        
# Actuele luchtdruk       
        file=open("/home/pi/Weerstation/02.Bestanden/b_pres01", "r")
        bar = file.readline()
        file.close()
        self.canvas.label=Label (text=(bar),font=("Helvetica", 12,"bold"),fg='white',background=bgkleur,) 
        self.canvas.label.place(x=340, y=100)
        
# Maximale luchtdruk
# Aanpassen file creation date met touch -d 20210101 filenaam
        file=open("/home/pi/Weerstation/02.Bestanden/b_press00_max_def", "r")
        bar = file.readline()
        file.close()
        huidige_datum=datetime.today().strftime('%Y-%m-%d')
        file_datum=datetime.fromtimestamp(getmtime("/home/pi/Weerstation/02.Bestanden/b_press00_max_def")).strftime('%Y-%m-%d')
        self.canvas.label=Label (text=(bar),font=("Helvetica", 12,"bold"),fg='white',background=bgkleur,) 
        self.canvas.label.place(x=340, y=160)
        if huidige_datum==file_datum:
            #print ('Nieuwe limiet in MAX luchtdruk')
            self.canvas.label=Label (text=(bar),font=("Helvetica", 12,"bold"),fg='red',background=bgkleur,) 
            self.canvas.label.place(x=340, y=160)
        else:
            #print ('Geen nieuwe limiet in MAX luchtdruk')
            self.canvas.label=Label (text=(bar),font=("Helvetica", 12,"bold"),fg='white',background=bgkleur,) 
            self.canvas.label.place(x=340, y=160)
        
        
# Minimale luchtdruk
        file=open("/home/pi/Weerstation/02.Bestanden/b_press00_min_def", "r")
        bar = file.readline()
        file.close()
        huidige_datum=datetime.today().strftime('%Y-%m-%d')
        file_datum=datetime.fromtimestamp(getmtime("/home/pi/Weerstation/02.Bestanden/b_press00_min_def")).strftime('%Y-%m-%d')
        
        if huidige_datum==file_datum:
            #print ('Nieuwe limiet in MIN luchtdruk')
            self.canvas.label=Label (text=(bar),font=("Helvetica", 12,"bold"),fg='red',background=bgkleur,) 
            self.canvas.label.place(x=340, y=180)
        else:
            #print ('Geen nieuwe limiet in MIN luchtdruk')
            self.canvas.label=Label (text=(bar),font=("Helvetica", 12,"bold"),fg='white',background=bgkleur,) 
            self.canvas.label.place(x=340, y=180)

        
        
# Laatste update tijd
##        now=datetime.today().strftime('%H-%M')
##        self.canvas.label=Label (text=(now),font=("Helvetica", 6,"bold"),fg='white',background='black') 
##        self.canvas.label.place(x=360, y=440)
##        self.canvas.label=Label (text="Versie 0822-1",font=("Helvetica", 6,"bold"),fg='white',background='black') 
##        self.canvas.label.place(x=360, y=420)
        
# Temperatuur Strand
        file=open("/home/pi/Weerstation/02.Bestanden/b_temp01", "r") #temp op strand
        temp_in= file.readline()
        file.close()
        self.canvas.label=Label (text=(temp_in),font=("Helvetica", 12,"bold"),fg='white',background=bgkleur,) 
        self.canvas.label.place(x=340, y=20)
        self.canvas.label2=Label(root,font=("Helvetica", 12,"bold"),fg='white',background=bgkleur, text='Temp Strand:')
        
# Temperatuur Gevoel
        file=open("/home/pi/Weerstation/02.Bestanden/b_tempgevoel", "r") #temp gevoel
        temp_in= file.readline()
        file.close()
        self.canvas.label=Label (text=(temp_in),font=("Helvetica", 12,"bold"),fg='white',background=bgkleur,) 
        self.canvas.label.place(x=340, y=40)
    
# Temperatuur Binnen via BME
        file=open("/home/pi/Weerstation/02.Bestanden/b_temp00", "r") #is temperatuur van BME200
        temp_up= file.readline()
        file.close()
        self.canvas.label=Label (text=(temp_up),font=("Helvetica", 12,"bold"),fg='white',background=bgkleur,)  
        self.canvas.label.place(x=340, y=60)

# Temperatuur Zeewater
        file=open("/home/pi/Weerstation/02.Bestanden/b_zeew01", "r") #zeewater temp
        hum01= file.readline()
        file.close()
        self.canvas.label=Label (text=(hum01),font=("Helvetica", 12,"bold"),fg='white',background=bgkleur,)  
        self.canvas.label.place(x=340, y=80)
#Forecast
        file=open("/home/pi/Weerstation/02.Bestanden/b_forecast", "r") 
        temp_in= file.readline()
        file.close()
        #Dit is om de de volgende regel leeg te maken #
        i = 1
        vul=' '
        while i < 180:
          vul=vul +' ' 
          i += 1
        self.canvas.label=Label (text=(vul),font=("Helvetica", 12,"bold"),fg='white',background=bgkleur,) 
        self.canvas.label.place(x=1, y=230)
        self.canvas.label=Label (text=(temp_in),font=("Helvetica", 12,"bold"),fg='white',background=bgkleur,) 
        self.canvas.label.place(x=1, y=230)
        self.canvas.label2=Label(root,font=("Helvetica", 12,"bold"),fg='white',background=bgkleur, text='Temp Strand:')
        


# Buienradar     
        filename = ("/home/pi/Weerstation/02.Bestanden/b_flag_regen")
        if (os.path.isfile(filename)):
            print ('Wait for file Regenradar')
            time.sleep(2)
        else:
            self.canvas.img1 = PhotoImage(file="/home/pi/Weerstation/05.Screen/b_regenradar.png")
            self.canvas.labela=Label(root, image=self.canvas.img1)
            self.canvas.labela.place(x=10, y=255)
# Barometer                  
        filename = ("/home/pi/Weerstation/02.Bestanden/b_flag_barometer")
        if (os.path.isfile(filename)):
            print ('Wait for file Barometer')
            time.sleep(3)
        else:
            self.canvas.img2 = PhotoImage(file="/home/pi/Weerstation/05.Screen/b_barometer.png")
            self.canvas.labelb=Label(root, image=self.canvas.img2)
            self.canvas.labelb.place(x=499, y=255)
            
# Getijden
        filename = ("/home/pi/Weerstation/02.Bestanden/b_flag_getijden")
        if (os.path.isfile(filename)):
           print ('Wait for file Getijden')
           time.sleep(3)
        else:
           self.canvas.img3 = PhotoImage(file="/home/pi/Weerstation/05.Screen/b_getij_indicator.png")
           self.canvas.labelb=Label(root, image=self.canvas.img3)
           self.canvas.labelb.place(x=650, y=10)
           file=open("/home/pi/Weerstation/02.Bestanden/b_getij_tijdstip", "r")
           getij = file.readline()
           file.close()
           self.canvas.label=Label (root,font=("Helevetica", 12, "bold"),fg='white',background=bgkleur,text=(getij))                  
           self.canvas.label.place(x=745, y=143)
           # Hoog of laag
           file=open("/home/pi/Weerstation/02.Bestanden/b_getij_hooglaag", "r")
           getij = file.readline()
           file.close()
           if getij == "laagtij":
              getij = "Laagwater:"
           if getij == "hoogtij":
              getij = "Hoogwater:"
           
           self.canvas.label=Label (root,font=("Helevetica", 12, "bold"),fg='white',background=bgkleur,text=(getij))                  
           self.canvas.label.place(x=640, y=143)
        
#Weeralarm indicator
        self.canvas.img9 = PhotoImage(file="/home/pi/Weerstation/05.Screen/b_weera_indicator.png")
        self.canvas.labelb=Label(root, image=self.canvas.img9)
        self.canvas.labelb.place(x=10, y=175)

# Textdeel
        self.canvas.label1=Label(root,fg='white',background=bgkleur,text='__________________________________________ ')
        self.canvas.label2a=Label(root,font=("Helvetica", 12,"bold"),fg='white',background=bgkleur, text='Gevoels Temp:')
        self.canvas.label3=Label(root,font=("Helvetica", 12,"bold"),fg='white',background=bgkleur, text='Temp Binnen:  ')
        self.canvas.label5=Label(root,font=("Helvetica", 12,"bold"),fg='white',background=bgkleur, text='Temp Zee:  ')
        self.canvas.label7=Label(root,font=("Helvetica", 12,"bold"),fg='white',background=bgkleur, text='Luchtdruk: ')
        self.canvas.label8=Label(root,font=("Helvetica", 12,"bold"),fg='white',background=bgkleur, text='Luchtdruk Max:')
        self.canvas.label9=Label(root,font=("Helvetica", 12,"bold"),fg='white',background=bgkleur, text='Luchtdruk Min:')
        self.canvas.label10=Label(root,fg='white',background=bgkleur,text='__________________________________________ ')
        

        self.canvas.label1.place(x=200,y=0) # Bovenste lijn
        self.canvas.label2.place(x=200,y=20) #Temp Strand
        self.canvas.label2a.place(x=200,y=40) #Gevoels Temperatuur
        self.canvas.label3.place(x=200,y=60) #Temp Binnen
        self.canvas.label5.place(x=200,y=80) #Temp Zee
        self.canvas.label7.place(x=200,y=100) #LD
        self.canvas.label8.place(x=200,y=160) #LD Max
        self.canvas.label9.place(x=200,y=180) #LD Min
        self.canvas.label10.place(x=200,y=200) # Onderste lijn
        
# Maanstand
        from PIL import ImageTk, Image
        
        file=open("/home/pi/Weerstation/02.Bestanden/b_maanstand", "r") 
        maanstand = file.readline()
        file.close()
        #Dit is om de de volgende regel leeg te maken #
        i = 1
        vul=' '
        while i < 25:
          vul=vul +' ' 
          i += 1
        
        
# Hier maak ik een kopie van de variable maanstand waarmee ik de teksten in NL omzet.
# Is niet de schoonheidsprijs maar je... anders te veel werk.
        nl_maanstand = ('Fout in text')
        if maanstand == ('Waxing Crescent'):
            nl_maanstand = ('Toenemende Maan')
        if maanstand == ('First Quarter'):
            nl_maanstand = ('Eerste Kwartier')
        if maanstand == ('Waxing Gibbous'):
            nl_maanstand = ('Wassende Maan')
        if maanstand == ('Full Moon'):
            nl_maanstand = ('Volle Maan')
        if maanstand == ('Waning Gibbous'):
            nl_maanstand = ('Afnemende Maan')
        if maanstand == ('Third Quarter'):
            nl_maanstand = ('Laatste Kwartier')
        if maanstand == ('Waning Crescent'):
            nl_maanstand = ('Asgrauwe Maan')
        if maanstand == ('New Moon'):
            nl_maanstand = ('Nieuwe Maan')    
        self.canvas.label=Label (text=(vul),font=("Helvetica", 12,"bold"),fg='white',background=bgkleur,) 
        self.canvas.label.place(x=320, y=440)
        self.canvas.label=Label (text=(nl_maanstand),font=("Helvetica", 10,"bold"),fg='white',background=bgkleur,)  
        self.canvas.label.place(x=355, y=440)
###Maanfase 1. Nieuwe maan
        if (maanstand)=='Waxing Crescent':
           self.canvas.img8 = PhotoImage(file="/home/pi/Weerstation/05.Screen/Moon_phase_1.png")
           self.canvas.labelb=Label(root, image=self.canvas.img8,borderwidth=0, highlightthickness=0)
           self.canvas.labelb.place(x=355, y=330)
###Maanfase 2. Eerste kwartier
        if (maanstand)=='First Quarter':
           self.canvas.img8 = PhotoImage(file="/home/pi/Weerstation/05.Screen/Moon_phase_2.png")
           self.canvas.labelb=Label(root, image=self.canvas.img8,borderwidth=0, highlightthickness=0)
           self.canvas.labelb.place(x=355, y=330)
#Maanfase 3. Wassende maan
        if (maanstand)=='Waxing Gibbous':
           self.canvas.img8 = PhotoImage(file="/home/pi/Weerstation/05.Screen/Moon_phase_3.png")
           self.canvas.labelb=Label(root, image=self.canvas.img8,borderwidth=0, highlightthickness=0,background='black')
           self.canvas.labelb.place(x=355, y=330)           
#Maanfase 4. Volle maan
        if (maanstand)=='Full Moon':
           self.canvas.img8 = PhotoImage(file="/home/pi/Weerstation/05.Screen/Moon_phase_4.png")
           self.canvas.labelb=Label(root, image=self.canvas.img8,borderwidth=0, highlightthickness=0)
           self.canvas.labelb.place(x=355, y=330)
#Maanfase 5. Afnemende maan
        if (maanstand)=='Waning Gibbous':
           self.canvas.img8 = PhotoImage(file="/home/pi/Weerstation/05.Screen/Moon_phase_5.png")
           self.canvas.labelb=Label(root, image=self.canvas.img8,borderwidth=0, highlightthickness=0)
           self.canvas.labelb.place(x=355, y=330)
#Maanfase 6. Laaste Kwartier
        if (maanstand)=='Third Quarter':
           self.canvas.img8 = PhotoImage(file="/home/pi/Weerstation/05.Screen/Moon_phase_6.png")
           self.canvas.labelb=Label(root, image=self.canvas.img8,borderwidth=0, highlightthickness=0)
           self.canvas.labelb.place(x=355, y=330)
#Maanfase 7. Asgrauwe maan
        if (maanstand)=='Waning Crescent':
           self.canvas.img8 = PhotoImage(file="/home/pi/Weerstation/05.Screen/Moon_phase_7.png")
           self.canvas.labelb=Label(root, image=self.canvas.img8,borderwidth=0, highlightthickness=0)
           self.canvas.labelb.place(x=355, y=330)
#Maanfase 8 Nieuwe Maan
        if (maanstand)=='New Moon':
           self.canvas.img8 = PhotoImage(file="/home/pi/Weerstation/05.Screen/Moon_phase_0.png")
           self.canvas.labelb=Label(root, image=self.canvas.img8,borderwidth=0, highlightthickness=0)
           self.canvas.labelb.place(x=355, y=330)

#Maanleeftijd
#        file=open("/home/pi/Weerstation/02.Bestanden/b_maanprocent", "r")
#        moon_age= file.readline()
#        file.close()
#        self.canvas.label=Label (text=(moon_age),font=("Helvetica", 8,"bold"),fg='white',background=bgkleur,) 
#        self.canvas.label.place(x=315, y=425)
           
        self.canvas.destroy()
        root.after(420000, self.changeImg)
    #360000 van gemaakt is 6 minuten op 27-03-2022
    #420000 van gemaakt is 7 minuten op 22-04-2023
        
###Signaal Foute Collector
## per afvraging indien positief een vlag opzetten en deze afvragen  bij Output        
        path = '/home/pi/Weerstation/05.Screen/b_abend2'
        check_file2 = os.path.isfile(path)
        #print(check_file2)
        path = '/home/pi/Weerstation/05.Screen/b_abend3'
        check_file3 = os.path.isfile(path)
        #print(check_file3)
### output

        if check_file2 == True or check_file3 == True:
           # print ("Foutsituatie")
            self.canvas.label = Label(root, text="*", font=("Arial", 12))
            self.canvas.label.place(x=700, y=195)  # Coördinaten (50px van links, 100px van boven)
            
        else:
            #print ("Normaal end")
            self.canvas.label = Label(root, text="  ", font=("Arial", 12), bg="black")
            self.canvas.label.place(x=700, y=195)  # Coördinaten (50px van links, 100px van boven)
  
    
        
app = Testi()


root.mainloop()


