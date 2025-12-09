from datetime import datetime
now=datetime.now()

import time


today = datetime.now()
##print(today)
##print('ctime  :', today.ctime())
##tt = today.timetuple()
##print('tuple  : tm_year  =', tt.tm_year)
##print('         tm_mon   =', tt.tm_mon)
##print('         tm_mday  =', tt.tm_mday)
##print('         tm_hour  =', tt.tm_hour)
##print('         tm_min   =', tt.tm_min)
##print('         tm_sec   =', tt.tm_sec)
##print('         tm_wday  =', tt.tm_wday)
##print('         tm_yday  =', tt.tm_yday)
##print('         tm_isdst =', tt.tm_isdst)
##print('ordinal:', today.toordinal())
##print('Year   :', today.year)
##print('Mon    :', today.month)
##print('Day    :', today.day)
##
##jaar= (today.year)
##print (jaar)
##jaar=float(jaar)
##
##maand=(today.month)
##print (maand)
##maand=float(maand)
##
##dag=(today.day)
##dag=float(dag)
##print (dag)
##
##totaal= (dag+maand+jaar)
##print (totaal)
today=time.strftime("%c")
print (today)

