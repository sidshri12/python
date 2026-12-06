import requests

def main():
    response = requests.get(
        "https://httpbin.org/image/png"
    )
    if response.status_code >= 400:
        print("Cant sucessfully recieve the information")
        return 

    with open(
        "test.png",
        mode="wb" #write binary mode
    ) as testpng:
        testpng.write(response.content)

    print("Saved testpng")
    print("Byte size:",len(response.content))

    
main()