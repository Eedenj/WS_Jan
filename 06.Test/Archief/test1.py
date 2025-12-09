from tkinter import *
import datetime
root = Tk()
class Testi():
    def __init__(self):
        global i_richting
        global richting
        file=open("/home/pi/Weerstation/02.Bestanden/b_windr_roos", "r")
        i_richting= file.readline()
        file.close()
       # print ("Herhaal")
        i_richting = (i_richting.lower())+ "_windroos.png"
        self.canvas = Canvas(root, width = 800, height = 480)
        self.img = PhotoImage(file=(i_richting))
        self.imgArea = self.canvas.create_image(0, 0, anchor = NW, image = self.img)
        self.canvas.place(x=10, y=10)

        print (i_richting)
        print ("step 1")
        self.changeImg()
        

    def changeImg(self):
        global i_richting
        global richting 
        file=open("/home/pi/Weerstation/02.Bestanden/b_windr_roos", "r")
        richting= file.readline()
        file.close()
        richting = (richting.lower())+ "_windroos.png"
        #print (richting)
        if richting ==i_richting:
            dummy='x'
        else:
            # Windrichting is veranderd
            self.canvas.img = PhotoImage(file=(richting))
            self.canvas.label=Label(root, image=self.canvas.img)
            self.canvas.label.place(x=10, y=10)
            print (richting)
        i_richting=richting
     
        root.after(1, self.windr)        

    def windr(self):
        file=open("/home/pi/Weerstation/02.Bestanden/b_windk", "r")
        windk= file.readline()
        file.close()
        self.canvas.label=Label (text=(windk)) 
        self.canvas.label.place(x=88, y=75) 
        root.after(20, self.time)

    def time(self):
        now=datetime.datetime.now()
        now=now.strftime("%H:%M:%S")
        self.canvas.label=Label (text=(now)) 
        self.canvas.label.place(x=1, y=180) 
        root.after(20, self.temp_in)

    def temp_in(self):
        file=open("/home/pi/Weerstation/02.Bestanden/b_temp01", "r")
        temp_in= file.readline()
        file.close()
        self.canvas.label=Label (text=(temp_in)) 
        self.canvas.label.place(x=180, y=10)
        root.after(20, self.temp_out)

    def temp_out(self):
        file=open("/home/pi/Weerstation/02.Bestanden/b_temp08", "r")
        temp_out= file.readline()
        file.close()
        self.canvas.label=Label (text=(temp_out)) 
        self.canvas.label.place(x=240, y=10)
        root.after(20, self.barometer)

    def barometer(self):
         self.canvas.img1 = PhotoImage(file="/home/pi/Weerstation/02.Bestanden/b_grafiek.png")
         self.canvas.labela=Label(root, image=self.canvas.img1)
         self.canvas.labela.place(x=10, y=200)
         root.after(10000, self.changeImg)
        
        

    
        

app = Testi()

root.mainloop() 
