import re
lines = [
    "2026-12-01 ERROR Disk full", # the level is all capslock, and the message is a combination of upper/lower letters and spaces
    "2026-12-01 INFO Backup done",
    "2026-12-02 ERROR Network down", 
    "bad line"
]
def main():
    fullPattern = r"(?P<date>\d{4}-\d{2}-\d{2}) (?P<level>[A-Z]+) (?P<msg>.+)"
    skipped = 0
    dictionariesInList = []
    for text in lines: #e.g "2026-12-01 ERROR Disk full"
        member = re.match(fullPattern, text)
        if member == None:
            print("Skipped:", text)
            skipped +=1 
        else:
           dictionariesInList.append(member.groupdict())  
    #Print only the messages from lines where the level is "ERROR". 
    print("-"*10 + "ERROR MESSAGES:" + "-" * 10)
    for dic in dictionariesInList:
        if dic['level'] == "ERROR":
            print(dic['msg'])
    print("-" * 35)
    print("Number of skipped lines:", skipped)

main()