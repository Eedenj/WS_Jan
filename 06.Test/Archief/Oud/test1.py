from tkinter import *

root = Tk()
class Testi():
    def __init__(self):
        self.canvas = Canvas(root, width = 800, height = 480)
        self.img = PhotoImage(file="1.png")
        self.imgArea = self.canvas.create_image(0, 0, anchor = NW, image = self.img)
        self.canvas.pack()
        #self.but1 = Button(root, text="press me", command=lambda: self.changeImg())
        #self.but1.place(x=10, y=10)
        root.after(1, self.changeImg)
        print ("step 1")

    def changeImg(self):
        print ("step 2")
        self.img = PhotoImage(file="2.png")
        self.canvas.itemconfig(self.imgArea, image=self.img)

print ("loop?")
app = Testi()

root.mainloop() 
