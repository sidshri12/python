import json

jsonlist = [
    '{"name": "him", "age":3, "level" : 100}',
    '{"name": "adea", "age":213, "level" : 123}',
    '{name: "dhwua", "age":123, "level" : 21938'
]

def main():
    for person in jsonlist:
        try:
            PersonInfo = json.loads(person)
            print(PersonInfo)
        except json.JSONDecodeError:
            print("This person's info is not JSON compatible")

main()