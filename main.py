import requests
import sys

url = "https://freepastebin.com/api/pastes"

print("Please enter content: ")
content = sys.stdin.read()

print()

print("Please Enter Title: ")
title = sys.stdin.read()

data = {
        "content": content,
        "title": title,
        "language": "text"
        }

print()
print("Doing Stuff...")

response = requests.post(url, json=data)
if not response.ok:
    print(f"HTTP Error Code: {response.status_code}")
    print(response.text)
else:
    print()
    print("Done!")
    print()
    result = response.json()

    paste_url = result["raw_url"]

    print(f"Your Paste: {paste_url}")
    print()
    print(f'Loadstring: \nloadstring(game:HttpGet("{paste_url}"))()')
