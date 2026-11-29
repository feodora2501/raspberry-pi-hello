import httpx
import json

from config import TOKEN

token = TOKEN
base_url=f"https://api.telegram.org/bot{token}"

client = httpx.Client()

def get_users():
    with open("src/users.json") as f:
        data = json.load(f)
        return data

def send_message(chat_id:int, ip:int):

    response = client.post(
        url=f"{base_url}/sendMessage",
        params={
            "chat_id": chat_id,
            "text": ip
        }
    )
    
    return response

def mass_message(ip):
    for user in get_users()["users"]:
        send_message(user, ip)
