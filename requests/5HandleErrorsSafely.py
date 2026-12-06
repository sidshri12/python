import requests

def safe_get(url, to=5):
    try:
        r = requests.get(
            url,
            timeout=to
        )
        r.raise_for_status()
        return r.json()
    except requests.ConnectionError:
        print("Connection error occured!")
        return None
    except requests.Timeout:
        print("Timeout error occured!")
        return None
    except requests.HTTPError:
        print("HTTP error occured!")
        return None
    

def main():
    print(safe_get("https://jsonplaceholder.typicode.com/posts/1"))
    print(safe_get("https://jsonplaceholder.typicode.com/posts/99999"))
    print(safe_get("https://this-site-does-not-exist-123.com"))
    print(safe_get("https://jsonplaceholder.typicode.com/posts/1", to=0.001))

main()