import json

Sid = {
    "name" : "sid",
    "age" : 17,
    "is_student" : True
}

def main():
    JSONsid = json.dumps(Sid)
    print(JSONsid)
    print(type(JSONsid))

main()