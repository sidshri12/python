import requests
import random

wordListAPI = "https://random-word-api.herokuapp.com/all"


def generateRandomWord():
    try:
        wordList = requests.get(
            wordListAPI,
            timeout=10
        )
        upperLimit = len(wordList.json())
        randomWord = wordList.json()[random.randint(0, upperLimit)] 
        return randomWord
    except (requests.RequestException, requests.Timeout, requests.ConnectionError):
        return None

