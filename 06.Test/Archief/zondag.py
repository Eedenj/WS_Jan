from tkinter import *
import tkinter as tk

class Testi():
    def __init__(self):
        self.canvas = Canvas(root, width = 300, height = 100)
        self.img = PhotoImage(file="2.png")
        self.imgArea = self.canvas.create_image(0, 0, anchor = NW, image = self.img)
        self.canvas.pack()
        self.changeImg()
     #   self.but1 = Button(root, text="press me", command=lambda: self.changeImg())
      #  self.but1.place(x=10, y=500)
        self.after(2000,changeImg)


    def changeImg(self):
        self.img = PhotoImage(file="2.png")
        self.canvas.itemconfig(self.imgArea, image = self.img)


root = Tk()
root.geometry("800x600")
app = Testi()

root.mainloop()
