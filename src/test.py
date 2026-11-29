import json

with open('users.json') as f:
    data = json.load(f)

for user in data["users"]:

    print(user)
