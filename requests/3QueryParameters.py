#pass parameters without building the URL by hand
import requests

dic = {
    "userId" : [1,2]
}

def main():
    url = "https://jsonplaceholder.typicode.com/posts"
    UrlInfo = requests.get(url, params=dic)
    print(UrlInfo.url) #new url built: "https://jsonplaceholder.typicode.com/posts?userId=1" 
    print("Number of responses:",len(UrlInfo.json()))

    for repsonseInfo in UrlInfo.json():
        print(f"User id {repsonseInfo["userId"]} says: '{repsonseInfo["title"]}'")

main()