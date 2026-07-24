#write a program that schedule a function to print?

import schedule
import time

def Display():
    print("Coding kar..!")

schedule.every(30).seconds.do(Display)

print("schedule started...")

while True:
    schedule.run_pending()
    time.sleep(1)