import requests


api_key = ""
with open("api.txt", "r") as f:
    for line in f:
        if line.startswith("api_key="):
            api_key = line.split("=", 1)[1].strip()


try:
    query = str(input("Enter keyword to find news:- "))
except:
    print("Unknown error occured")
    
result = query.replace(" ", "_")


url = f"https://newsapi.org/v2/everything?q={result}&from=2025-07-31&sortBy=publishedAt&apiKey={api_key}"

r = requests.get(url)

data = r.json()

articles = data["articles"]

for article in articles:
    display = f"Title: {article["title"]} \nDescription: {article["description"]} \nURL:{article["url"]}"
    print(display)
    print("\n_____________________________________________________________________________________________________________\n")
    