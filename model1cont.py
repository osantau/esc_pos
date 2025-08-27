import sys
import time
import random
import decimal
from datetime import datetime, timedelta,date
from escpos import *
import calendar

p = printer.Usb(0x04b8,0x0202)

class tempList:
    def __init__(self,id,strx):
        self.id = int(id)
        self.strx = strx

minus = str(sys.argv[9])

if minus == 'X':
    minus = "-"
else:
    minus = " "

list = []
start_date = str(sys.argv[2]) + " " + str(sys.argv[3])
end_date = str(sys.argv[4]) + " " + str(sys.argv[5])
new_day = ""
datetime_start_date = datetime.strptime(start_date,'%d/%m/%y %H:%M:%S')
datetime_end_date = datetime.strptime(end_date,'%d/%m/%y %H:%M:%S')
startdatecount = datetime.strptime(str(sys.argv[2]),'%d/%m/%y')

startrange = int(sys.argv[6])
endrange = int(sys.argv[7])

start_hours = 22
start_minutes = 00

nr_veh = str(sys.argv[8])

constlength = int(sys.argv[1])

length =  int(sys.argv[1])
hours = ""
#calc no days
no_dayss = datetime_end_date - datetime_start_date
no_days = int(no_dayss.days)

k = 0
p.set('left','a','a',1,2,2)
p.line_spacing(80,180)   
cribo = " SC GAL EXPRES SRLRL\n"
p.text(cribo)
p.set('left','a','a',1,1,1)
p.text(nr_veh + " SNR 11509788\n")
p.text(calendar.day_name[datetime_end_date.weekday()] + " " + end_date)
p.text("\nCompartment 1, Sample rate: " + str(constlength) + " " + "min\n")
p.set('left','a','a',1,2,2)
p.text("NUMERICAL\n")
p.set('left','a','a',1,1,1)
p.text("T1 Sensor 1    [Temp, standard]\n")
p.text("To: " + str(calendar.day_name[datetime_end_date.weekday()]) + " " + end_date + "\n")
p.text("        T1\n")
p.text("        C\n")

i = 1
count = 0.
prev = 0
act_nr_days = 0
nr_k = 1
counter = 0
constModel = 1
while True:
    i +=1
    count += 1
    counter +=1
    print(counter)
    endhour = start_hours + (length // 60)
    endminute = start_minutes + (length % 60)
    endhour += endminute // 60
    endminute = endminute % 60
    endhour = endhour % 24
    print(constModel)
    if len(str(endhour)) == 1:
         endhour = "0" + str(endhour)
    if len(str(endminute)) == 1:
         endminute = "0" + str(endminute)
    if int(endhour) < int(prev):
        count +=1
        new_day = startdatecount + timedelta(days=nr_k)
        nr_k += 1
        objA = str(calendar.day_name[new_day.weekday()]) + " " + datetime.strftime(new_day, "%d/%m/%Y")
        list.append( tempList(count,objA) )         
        act_nr_days += 1
    if constModel == counter:
       print("test")
       nrDec = decimal.Decimal(random.randrange(startrange,endrange))/100
       nrDecRound = round(nrDec,1)
       decRandNr = minus + str(nrDecRound)
       if constModel == counter:
        	  counter = 0
       		  constModel = random.randrange(7,12) 
    objB = '{}:{}  {}'.format(endhour,endminute, decRandNr)
    list.append( tempList(count,objB) )
    length = length + constlength
    prev = int(endhour)
    if(act_nr_days == no_days):
            if int(endhour) >= int(datetime_end_date.hour):
                break


list.sort(key=lambda x: x.id, reverse=True)
p.set('left','b','a',1,1)
p.line_spacing(60,180)
for obj in list:
       p.text(obj.strx + "\n")

p.cut()
