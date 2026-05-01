from datetime import datetime, timedelta
from twilio.rest import Client
import time, json
from auth import *

print(datetime.now())

sid = SID
auth_token=AUTH_TOKEN
client = Client(sid, auth_token)
num = NUM

message = client.messages.create(
    from_="whatsapp:+14155238886",
    to=f"whatsapp:{num}",
    content_sid="HXb5b62575e6e4ff6129ad7c8efe1f983e",
    content_variables=json.dumps({"1": "22 July 2026", "2": "3:15pm"}),
)

print(message.body)