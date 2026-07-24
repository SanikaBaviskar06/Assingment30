#create a task that executes every day at 9:00 am and prints?

import schedule
import time

def Display():
    print("Namskar...")

schedule.every().day.at("02:00").do(Display)

print("schedular started...")

while True:
    schedule.run_pending()
    time.sleep(1)