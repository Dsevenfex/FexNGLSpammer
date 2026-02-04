<div align="center">

# FexNGLSpammer

<pre>
     ███▄    █   ▄████  ██       
     ██ ▀█   █  ██▒ ▀█▒ ██       
    ▓██  ▀█ ██▒▒██░▄▄▄░ ██       
    ▓██▒  ▐▌██▒░▓█  ██▓ ██       
    ▒██░   ▓██░░▒▓███▀▒ ████████ 
    ░ ▒░   ▒ ▒  ░▒   ▒  ▒ ▒  ▒▒ ░ 
    ░ ░░   ░ ▒░  ░   ░  ░ ░  ░ ░ 
       ░   ░ ░ ░ ░   ░    ░  ░   
             ░       ░       ░  ░
</pre>

</div>
FexNGLSpammer is a high-performance, multi-threaded Python tool designed to automate message submissions on NGL.link. It features a clean CLI interface, input validation, and real-time logging.

---
## ⚠️Disclaimer

### This tool is for educational purposes only. Any misuse for harassment, spamming, or other malicious activities is strictly prohibited and violates NGL.link's terms of service. The developer is not responsible for any misuse of this tool.
---

## Features

- Multi-threading for high-speed message delivery  
- Input validation to ensure correct usernames and message counts  
- User-Agent rotation via a user-agents.txt file for better anonymity  
- Real-time logging with timestamps and HTTP status codes  
- Graceful exit using Ctrl + C  

---

## Installation

#### 1. Clone the repository:
   ```bash
   git clone https://github.com/DsevenFex/FexNGLSpammer.git
   cd FexNGLSpammer
   ```
#### 2. Create and Activate a Virtual Environment:
  *   **Linux/macOS:**
        ```bash
        python3 -m venv venv
        source venv/bin/activate
        ```
  *   **Windows:**
        ```bash
        python -m venv venv
        .\venv\Scripts\activate
        ```
#### 3. Install Dependencies:
```bash
pip install -r requirements.txt
```
#### 4. Run:
```bash
python FexNGLSpammer.py
```
## You will be prompted to:
1. Enter the target username
2. Enter the message
3. Set the total number of messages
4. Specify the delay (in seconds) between request
