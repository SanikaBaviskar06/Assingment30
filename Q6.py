#write a script that schedules the following tasks?

import schedule
import time

def Lunch():
    print("Lunch Time !")

def WrapUp():
    print("Wrap up work")

schedule.every().day.at("18:00").do(WrapUp)

print("scheduler started...")

while True:
    schedule.run_pending()
    time.sleep(1)
