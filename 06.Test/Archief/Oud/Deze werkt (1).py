from tkinter import * 
import shutil
def update_image():
        global tkimg1
        tkimg1 = PhotoImage(file='1.png')
        label.config( image = tkimg1)
        label.after(1000, update_image)
        print ("Updated");
 
 
w = Tk()
#im = Image.open('1.png')
tkimg1 = PhotoImage(file='1.png')
label =  Label(w, image=tkimg1)
print ("Loaded")
#label.pack()
label.place(x=10, y=130)
w.after(1000, update_image)
w.mainloop()
 
