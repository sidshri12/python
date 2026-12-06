import requests

def main():
    url = "https://jsonplaceholder.typicode.com/users/1"
    UrlInfo = requests.get(url)
    UrlText = UrlInfo.text
    print(UrlText[0:100]) #print first 100 characters of response.text  
    
    print("\nHeaders:", UrlInfo.headers)  #HTTP headers are hidden metadata labels that tell servers and browsers how to handle web data sent in requests and responses.
    print("\nContent type:", UrlInfo.headers["Content-Type"])#checking the content type
    JSONUrlInfo = UrlInfo.json()

    print(f"User name: {JSONUrlInfo["name"]}, \nUser email: {JSONUrlInfo["email"]},\nUser city: {JSONUrlInfo["address"]["city"]}")

    print("\nType:", type(UrlInfo.text))
    print("\nJSON type:", type(UrlInfo.json()))
    
main()