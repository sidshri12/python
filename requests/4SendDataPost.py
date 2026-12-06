import requests

dic = {
    "title" : "Python title",
    "body" : "Hello, learning python",
    "userId" : 1234
}

def main():
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.post(
        url,
        json=dic,
        timeout=5
    ) #Your dictionary, converted to JSON text and sent

    jsonResponse = response.json() #The server's reply, converted from JSON text back into a dictionary
    print("Status code:", response.status_code)
    print("JSON response:\n",jsonResponse)
    jsonRTitle = jsonResponse["title"]
    jsonRId = jsonResponse["id"]
    
    if jsonRTitle == dic["title"]:
        print("Titles match!")
    else:
        print("Titles do not match!")

    #Check if it exists on the actual server
    OurUsersPosts = requests.get(
        url,
        params = {
            "userId" : dic["userId"]
        }
    ) #It asks the server for all posts that belong to a particular user, and stores the server's reply in resp

    OurUsersPostsJSON = OurUsersPosts.json()
    print("Server info json:", OurUsersPostsJSON)

    for post in OurUsersPostsJSON:
        if post["id"] == jsonRId:
            print("post exists on server")
            break
    else:
        print("post does not exist on server.") #only runs if the loop finishes normally without hitting the break statement

    
main()