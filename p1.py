from datetime import datetime, timedelta
from twilio.rest import Client
import time
from auth import *

print(datetime.now())

sid = SID
auth_token=AUTH_TOKEN
client = Client(sid, auth_token)
num = NUM
'''
message = client.messages.create(
    from_="whatsapp:+14155238886",
    body="Hello, there!",
    to="whatsapp:+15005550006",
)
'''

def send_whatsapp(number, msgbody):
    # Ensure the number starts with 'whatsapp:'
    if not number.startswith("whatsapp:"):
        number = f"whatsapp:{number}"
        
    try:
        msg = client.messages.create(
            from_="whatsapp:+14155238886", # Your Sandbox Number
            body=msgbody,
            to="whatsapp:{number}"
        )
        print(f"[{datetime.now()}] Success! SID: {msg.sid}")
    except Exception as e:
        print(f"[{datetime.now()}] Error: {e}")

# Example call
for i in range(1):
    send_whatsapp(f"{num}", "Ohio rishad! This message is coming from the script.")
    time.sleep(10)