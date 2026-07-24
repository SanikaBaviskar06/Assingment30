#schedule a task that executes evry five minitus

import schedule
import time
from datetime import datetime

def Display():
    fobj = open("Marvellous.txt","a")
    fobj.write("Task executed at:" + datetime.now().strftime("%d-%m-%y %I:%M:%S %p") + "\n")
    fobj.close()

schedule.every(5).minutes.do(Display)

while True:
    schedule.run_pending()
    time.sleep(1)