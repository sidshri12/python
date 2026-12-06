settings = {
    "volume" : 5,
    "brightness" : 7
}

def main():
    settings.update({"volume" : 8})
    settings.update({"mode" : "dark"})
    print(settings.pop("brightness"))
    settings.setdefault("Language", "English")
    settings.setdefault("Language", "French")
    print(settings)
main()