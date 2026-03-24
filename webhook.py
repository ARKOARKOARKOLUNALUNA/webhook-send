# this is how to send webhooks
import requests
webhook = "webhook goes here"
payload = {
   "content": "WebHook Test",
   "username": "WebHook Bot",
   "avatar_url": "https://imgur.com/yqYftWs.png" # i love tifa <3
}
response = requests.post(webhook, json=payload)
print("Sent the WebHook")
