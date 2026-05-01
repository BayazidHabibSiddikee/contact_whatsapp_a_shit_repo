from twilio.rest import Client

account_sid = SID
auth_token = AUTH_TOKEN
client = Client(account_sid, auth_token)

message = client.messages.create(
  from_='whatsapp:+14155238886',
  content_sid='HXb5b62575e6e4ff6129ad7c8efe1f983e',
  content_variables='{"1":"12/1","2":"3pm"} Ohio gujaimos whatapp ki chole shob ঠিক আছে?',
  to=f'whatsapp:{number}'
)

print(message.sid)