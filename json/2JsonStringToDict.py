import json

JsonString = '{"user": "blah", "friend": "jmf", "level" : 3, "inventory" : ["bat", "choc", "apple"]}'

def main():
    JsonObjectOfString = json.loads(JsonString)
    print("Type:", type(JsonObjectOfString))
    print("User:", JsonObjectOfString["user"])
    print("Friend:", JsonObjectOfString["friend"])

main()