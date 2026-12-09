#Daemon thread
import threading
import time

def task():
    while True:
        print(f"Monitoring...")
        time.sleep(2)

t=threading.Thread(target=task,daemon=True)
t.start()

print("Main program finished")

#Non-daemon thread
import threading
import time

def task():
    while True:
        print(f"Monitoring...")
        time.sleep(2)

t=threading.Thread(target=task)
t.start()

print("Main program finished")