import requests

query = input("What do you want to know? ")
api = "0bc985662a04457ab34af28835d31caf"

url = f"https://newsapi.org/v2/everything?q={query}&from=2026-05-05&to=2026-05-05&sortBy=popularity&apiKey={api}"


print(url)
r = requests.get(url)

data = r.json()
articles = data["articles"]

for index, article in enumerate(articles):
    print(index +1, article["title"], article["url"])
    
    print("\n----------------------------------------------------\n")