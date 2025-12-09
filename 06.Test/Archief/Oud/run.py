import shutil
import time
import os
x=1
teller = 1
print (teller)
while(1==1):
    file = open("vraag", "w")
    file.write("HALLO")
    file.close()
    shutil.copyfile("n_windroos.png", "windroos.png")
    os.remove("vraag")           
    print ('Noord')
    time.sleep(5)

    file = open("vraag", "w")
    file.write("HALLO")
    file.close()
    shutil.copyfile("o_windroos.png", "windroos.png")
    os.remove("vraag")
    print ('Oost')
    time.sleep(5)

    file = open("vraag", "w")
    file.write("HALLO")
    file.close()
    shutil.copyfile("z_windroos.png", "windroos.png")
    os.remove("vraag")           
    print ('Zuid')
    time.sleep(5)
    
    file = open("vraag", "w")
    file.write("HALLO")
    file.close()
    shutil.copyfile("w_windroos.png", "windroos.png")
    os.remove("vraag")           
    print ('West')
    time.sleep(5)
    

