import json
import requests

domain = "https://typicode.com"
url = f"https://jsonplaceholder.typicode.com/posts"

response = requests.get(url)
response.raise_for_status()
posts = response.json()

with open("posts.json", "w", encoding="utf-8") as file:
    json.dump(posts, file, indent=4)

print(f"Successfully saved {len(posts)} posts to posts.json")
