#!/usr/bin/python3
# Testscript wegschrijven en verwijden record bij normaal einde.
import os.path

path = 'b_abendcol1'

check_file = os.path.isfile(path)

print(check_file)

# output
if check_file == True:
    print ("fffff")
# True
