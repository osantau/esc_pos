import sys
import time
import random
import decimal
from datetime import datetime, timedelta,date
from escpos import printer
import calendar
from dummy_printer import DummyPrinter

# original p = printer.Usb(0x04b8,0x0202)
# p = printer.Usb(0x1fc9,0x2016)
p = DummyPrinter()
p.text("test\n")
# p.set('left','a','a',1,1,1)
# p.set('left','a',1,1,1)
p.text("Hello World\n")
p.text("Hello World\n")
p.text("Hello World\n")
p.text("Hello World\n")
p.text("Hello World\n")
p.cut()