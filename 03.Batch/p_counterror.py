# Dit script checkt of er meer dan een aantal keer een collector abnormaal zijn geeindingd

count = 0
with open("/home/pi/Weerstation/02.Bestanden/b_col1", 'r') as fp:
    for count, line in enumerate(fp):
        pass
print('Total Lines', count +1)
if count > 2 :
    print ("Te veel fouten")
    file = open("/home/pi/Weerstation/02.Bestanden/b_abendcol1", "a")
    file.write('Fout \n')
    file.close()
else:
    print ('ok')   
