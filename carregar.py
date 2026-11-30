from datetime import datetime
import time
import requests
import json

def carrega():
    try:
        url = 'https://gorest.co.in/public/v2/users'
        response = requests.get(url)
        f = open('misdatos.csv', 'a', encoding="UTF-8")

        for linia in response.json():
             f.write(linia['name'] + ";" + linia['email'] + "\n")
        f.close()
        with open('misdatos.csv', 'r', encoding="UTF-8") as f:
            total = len(f.readlines())
        print("Generats users: ", total)
        return("Generats users: ", total)
    except Exception as e:
        print("Error, users no generats", e)
        return("Error, users no generats", 0)
    
if __name__ == '__main__':
    carrega()

