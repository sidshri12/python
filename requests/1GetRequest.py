import requests
import json

url = "https://jsonplaceholder.typicode.com/posts/1"
infoFromURL = requests.get(url)
print(infoFromURL) #status code
print(infoFromURL.ok) #response.ok, gives quick true/false instead of status check
jsonReponse = infoFromURL.json() #gets the real dictionairy
formattedJsonResponse = json.dumps(jsonReponse, indent=4) #gets a string in a formatted way.

print(formattedJsonResponse)
print("Title:", jsonReponse["title"])
