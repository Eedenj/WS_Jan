# Dit script doet een reset van eerder gementen min's en max's temperaturen. geen luchtruk
file = open("/home/pi/Weerstation/02.Bestanden/b_temp01", "r")
cur_01 = file.readline()
file.close()
file = open("/home/pi/Weerstation/02.Bestanden/b_temp01_min", "w")
file.write(cur_01)
file.close()
file = open("/home/pi/Weerstation/02.Bestanden/b_temp01_max", "w")
file.write(cur_01)
file.close()
file = open("/home/pi/Weerstation/02.Bestanden/b_temp08", "r")
cur_01 = file.readline()
file.close()
file = open("/home/pi/Weerstation/02.Bestanden/b_temp08_min", "w")
file.write(cur_01)
file.close()
file = open("/home/pi/Weerstation/02.Bestanden/b_temp08_max", "w")
file.write(cur_01)
file.close()



