import json
import datetime

dictionairy = {
    "name" : "José",
    "age" : 132,
    "date" : datetime.date.today()
}

def main():
    print(json.dumps(dictionairy, default=str))
    print(json.dumps(dictionairy, ensure_ascii=False, default=str))

main()