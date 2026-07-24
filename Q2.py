#write a python program that display the current date and time after evry one minute?

import schedule
import time
from datetime  import datetime

count = 0

def DisplayDateTime():
    global count
    now =datetime.now()

    print("current data and time :", now.strftime("%d-%m-%Y %I:%M:%S %p"))
    count +=1

schedule.every(1).minutes.do(DisplayDateTime)

while count <5:
    schedule.run_pending()
    time.sleep(1)