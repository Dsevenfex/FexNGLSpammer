import requests
import string
import random
import os
import time 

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
        "Accept": "application/json, text/plain, */*",
        "Content-Type": "application/json-patch+json", 
        "os": "web",
        "Origin": "https://ngl.link",
        "Referer": f"https://ngl.link/{username}",
    }
    
    response = requests.post('https://ngl.link/api/submit', headers=headers, data=playload)
    return response.status_code

def main():
    os.system('cls' if os.name == 'nt' else 'clear')
    print(r"""
 $$$$$$$$\                   $$\   $$\  $$$$$$\  $$\       
 $$  _____|                  $$$\  $$ |$$  __$$\ $$ |       
 $$ |     $$$$$$\  $$\   $$\ $$$$\ $$ |$$ /  \__|$$ |       
 $$$$$\ $$  __$$\ \$$\ $$  |$$ $$\$$ |$$ |$$$$\ $$ |       
 $$  __|$$$$$$$$ | \$$$$  / $$ \$$$$ |$$ |\_$$ |$$ |       
 $$ |   $$  ____| $$  $$<  $$ |\$$$ |$$ |  $$ |$$ |       
 $$ |   \$$$$$$$\ $$  /\$$\ $$ | \$$ |\$$$$$$  |$$$$$$$$\ 
 \__|    \_______|\__/  \__|\__|  \__| \______/ \________|
""")
    
    nglusername = input("Username: ")
    message = input("Message: ")
    Count = int(input("Count: "))
    delay = float(input("Delay (sec): "))
    
    value = 0
    while value < Count:
        status = ngl(nglusername, message) 
        
        if status == 200:
            value += 1
            print(f"[{value}] {status}")
        else:
            print(f"[-] {status}")
            
        time.sleep(delay)

if __name__ == "__main__":
    main()