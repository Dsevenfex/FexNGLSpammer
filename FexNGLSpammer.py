import requests
import string
import random
import os
import time 
import threading
from colorama import Fore, Style


def deviceId():
    characters = string.ascii_lowercase + string.digits
    return f"{''.join(random.choices(characters, k=8))}-{''.join(random.choices(characters, k=4))}-{''.join(random.choices(characters, k=4))}-{''.join(random.choices(characters, k=4))}-{''.join(random.choices(characters, k=12))}"

def generate_user_agent():
    try:
        with open('user-agents.txt', 'r') as file:
            user_agents = file.readlines()
            return random.choice(user_agents).strip()
    except:
        return "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36"

def ngl(username, message):
    playload = {
        "username": username,
        "question": message,
        "deviceId": deviceId(), 
        "gameSlug": "",
        "referrer": ""
    }

    headers = {
        "Host": "ngl.link",
        "User-Agent": generate_user_agent(),
        "Accept": "/",
        "Accept-Language": "en-US,en;q=0.9",
        "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
        "X-Requested-With": "XMLHttpRequest",
        "Origin": "https://ngl.link/",
        "Referer": f"https://ngl.link/%7Busername%7D",
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "same-origin", 
        "Connection": "keep-alive"
    }
    
    response = requests.post('https://ngl.link/api/submit', headers=headers, data=playload)
    return response.status_code

def main():
    os.system('cls' if os.name == 'nt' else 'clear')
    print(Fore.RED + r"""
    
     ███▄    █   ▄████  ██       
     ██ ▀█   █  ██▒ ▀█▒ ██       
    ▓██  ▀█ ██▒▒██░▄▄▄░ ██       
    ▓██▒  ▐▌██▒░▓█  ██▓ ██       
    ▒██░   ▓██░░▒▓███▀▒ ████████ 
    ░ ▒░   ▒ ▒  ░▒   ▒  ▒ ▒  ▒▒ ░ 
    ░ ░░   ░ ▒░  ░   ░  ░ ░  ░ ░ 
       ░   ░ ░ ░ ░   ░    ░  ░   
             ░       ░       ░  ░
                                 
          [ FexNGLSpammer ]
    """ + Style.RESET_ALL)
    while True:
        nglusername = input(f"{Fore.RED}[+] Username: ")
        if nglusername == "" or nglusername == " ":
           print("[!] Enter Username")
        else:
            break
    while True:
        message = input("Message: ")
        if message == "" or message == " ":
           print("[!] Enter Message")
        else:
            break
    while True:
        try:
            Count = int(input("Count: "))
            if Count == 0:
                print("[!] Enter Positive Number")
            else:
                 break
        except:
            print("[!] Enter Positive Number")
    while True:
            try:
               delay = float(input("Delay (sec): "))
               break
            except:
               print("[!] Enter Number")

            

    threads_count = 10
    value = 0
    lock = threading.Lock()

    def worker():
        nonlocal value
        while True:
            with lock:
                if value >= Count:
                    break
            
            status = ngl(nglusername, message)

            with lock:
                if status == 200:
                    if value < Count:
                        value += 1
                        print(f"[{value}] {status}")
                else:
                    print(f"[-] {status}")

            if delay > 0:
                time.sleep(delay)

    threads = []
    for _ in range(threads_count):
        t = threading.Thread(target=worker, daemon=True)
        t.start()
        threads.append(t)

    try:
        while any(t.is_alive() for t in threads):
            time.sleep(0.5)
    except KeyboardInterrupt:
        print(f"\n{Fore.GREEN}[!] Stopping spammer...{Style.RESET_ALL}")

if __name__ == "__main__":
    main()