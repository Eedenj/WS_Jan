from tkinter import *
#Hier was ik mee bezig#
root = Tk()
class Testi():
    def __init__(self):
        self.canvas = Canvas(root, width = 800, height = 480)
        self.img = PhotoImage(file="nw_windroos.png")
        self.imgArea = self.canvas.create_image(0, 0, anchor = NW, image = self.img)
        self.canvas.pack()
        root.after(2000, self.changeImg)
        print ("step 1")

    def changeImg(self):
        print ("step 2")
      #  self.img = PhotoImage(file="nw_windroos.png")
       # self.canvas.itemconfig(self.imgArea, image=self.img)
        self.pipo()
        

    def pipo(self):
        print ("step 3")
       # self.img = PhotoImage(file="zw_windroos.png")
        #self.canvas.itemconfig(self.imgArea, image=self.img)
        self.canvas.label=Label (text="text")
        #self.canvas.pack()
        self.canvas.place(x=50, y=10)
        root.after(2000, self.changeImg)
        
print ("loop?")
app = Testi()

root.mainloop() 
