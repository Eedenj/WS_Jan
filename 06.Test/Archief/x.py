from tkinter import *

root =Tk()

photoa=PhotoImage(file="1.png")
labela=Label(root,image=photoa)
labela.place(x=240, y=110)


photo=PhotoImage(file="2.png")
label=Label(root,image=photo)
label.place(x=0, y=10)

root.mainloop()
