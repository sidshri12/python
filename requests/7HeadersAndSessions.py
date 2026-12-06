import requests


def main():
    url = "https://httpbin.org/headers"
    response = requests.get(
        url,
        headers={
            "X-Student" : "Learning-python"
        }
    )
    print(response.json())

    session = requests.Session()

main()