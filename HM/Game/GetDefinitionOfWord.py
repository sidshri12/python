import requests

dictioniaryAPI = "https://freedictionaryapi.com/api/v1/entries/en/"

def get_definition_of_word(word):
    try:
        response = requests.get(
            dictioniaryAPI + word,
            timeout=10
        )
        response.raise_for_status()

        data = response.json()
        definition = data["entries"][0]["senses"][0]["definition"]
        return definition
    except (requests.RequestException, KeyError, IndexError):
        return None
    
