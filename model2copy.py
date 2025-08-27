import sys
import time
import random
import decimal
from datetime import datetime, timedelta,date
from escpos import printer
import calendar

# p = printer.Usb(0x04b8,0x0202)
p = printer.Usb(0x1fc9,0x2016)

class tempList:
	def __init__(self,id,strx):
		self.id = int(id)
		self.strx = strx

minus = str(sys.argv[9])

if minus == 'X':
	minus = "-"
else:
	minus = " "
minusbi = str(sys.argv[12])

if minusbi == 'X':
	minusbi = "-"
else:
	minusbi = " "

list = []
start_date = str(sys.argv[2]) + " " + str(sys.argv[3])
end_date = str(sys.argv[4]) + " " + str(sys.argv[5])
new_day = ""
datetime_start_date = datetime.strptime(start_date,'%d/%m/%y %H:%M:%S')
datetime_end_date = datetime.strptime(end_date,'%d/%m/%y %H:%M:%S')
startdatecount = datetime.strptime(str(sys.argv[2]),'%d/%m/%y')

#current date
currentDateK = startdatecount

startrange = int(sys.argv[6])
endrange = int(sys.argv[7])

startrangebi = int(sys.argv[10])
endrangebi = int(sys.argv[11])

#se schimba manual ora inainte cu 30 min fata de ora de incepere
start_hours = 17
start_minutes = 30

nr_veh = str(sys.argv[8])

constlength = int(sys.argv[1])

length =  int(sys.argv[1])
hours = ""
#calc no days
no_dayss = datetime_end_date - datetime_start_date
no_days = int(no_dayss.days)

p.set('left','a',True,1,2,2)
p.line_spacing(80,180)
cribo = "SC GALEXPRES SRL \n"
p.text(cribo)
p.set('left','a',True,1,1,2)
p.text(nr_veh + " SNR 10639101  \n")
p.text("MONDAY 14/08/2023  \n")
p.text("Sample rate: " + str(constlength) + " " + "min\n") 
p.text("T1: aer retur\n")
p.text("T2: in spate\n")
#p.text("To: "Monday 31/03/20 12:11:39  "\n") 
p.text("            T1  T2\n")
p.text("            C   C \n")


i = 1
count = 0.
prev = 0
act_nr_days = 0
nr_k = 1
while True:
	i +=1
	count += 1
	endhour = start_hours + (length // 60)
	endminute = start_minutes + (length % 60)
	endhour += endminute // 60
	endminute = endminute % 60
	endhour = endhour % 24
	if len(str(endhour)) == 1:
		 endhour = "0" + str(endhour)
	if len(str(endminute)) == 1:
		 endminute = "0" + str(endminute)
	if int(endhour) < int(prev):
		count +=1
		new_day = startdatecount + timedelta(days=nr_k)
		currentDateK = new_day
		nr_k += 1
		objA = str(calendar.day_name[new_day.weekday()]) + " " + datetime.strftime(new_day, "%d/%m/%Y")
		act_nr_days += 1
	nrDec = decimal.Decimal(random.randrange(startrange,endrange))/100
	nrDecRound = round(nrDec,1)
	decRandNr = minus + str(nrDecRound)

	nrDecBi = decimal.Decimal(random.randrange(startrangebi,endrangebi))/100
	nrDecRoundBi = round(nrDecBi,1)
	decRandNrBi = minusbi + str(nrDecRoundBi)	
	currDate = datetime.strptime(str(currentDateK),'%Y-%m-%d %H:%M:%S')
	currDateFinal =  datetime.strftime(currDate,'%d/%m')
	objB = '{} {}:{}  {}  {}'.format(currDateFinal,endhour,endminute, decRandNr, decRandNrBi)
	list.append( tempList(count,objB) )
	length = length + constlength
	prev = int(endhour)
	if(act_nr_days == no_days):
		if int(endhour) >= int(datetime_end_date.hour):
			break
list.sort(key=lambda x: x.id, reverse=False)
p.set('left','b',True,1,1)
p.line_spacing(60,180)
for obj in list:
       p.text(obj.strx + "\n")         
p.cut()


