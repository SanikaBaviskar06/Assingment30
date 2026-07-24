#write a python program that performs a file backup every hour?

import schedule  #backup schedule
import time      #program chalu
import shutil    #file copy sathi use kel jat
import os        #file name and path handel karnyasathi
from datetime import datetime  #current date
 
source = input("enter sourec file path :")
Destination = input("Enter destination folder path :")

def backup():
    Name = os.path.basename(source)

    FileName, Extension = os.path.splitext(Name)

    Current = datetime.now().strftime("%d_/%m_/%Y_%H_%M_%S")

    NewFile =FileName + "_" + Current +Extension

    shutil.copy(source, os.path.join(Destination, NewFile))

    fobj = open("backup_log.txt", "a")

schedule.every().hour.do(backup)

while True:
    schedule.run_pending()
    time.sleep(1)
