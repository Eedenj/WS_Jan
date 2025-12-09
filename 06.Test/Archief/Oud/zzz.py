from tkinter import *

class Testi():
    def __init__(self):
        self.canvas = Canvas(root, width = 300, height = 100)
        self.img = PhotoImage(file="2.png")
        self.imgArea = self.canvas.create_image(0, 0, anchor = NW, image = self.img)
        self.canvas.pack()
        print ('def')
        #root.after(2000,self.changeImg)
        self.but1 = Button(root, text="press me", command=lambda: self.changeImg())
        self.but1.place(x=10, y=50)
        
        


    def changeImg(self):
        self.img = PhotoImage(file="1.png")
        self.canvas.itemconfig(self.imgArea, image = self.img)
        print ('img')


root = Tk()
#root.geometry("800x600")
root.after(2000,Testi)
print ('loop')
root.mainloop()
