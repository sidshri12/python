import re
log = """Error: disk full
info: ok 
ERROR: network down 
warning: low memory 
error: retry failed""" 
def main():
    errorPattern = r"error"
    # Reusable pattern that ignores capitalisation
    error_pattern = re.compile(r"error", re.IGNORECASE)
    allErrors = error_pattern.findall(log)

    print(allErrors)
    
    newLineSplitPattern = r"\n"
    allLines = re.split(newLineSplitPattern, log)
    for line in allLines:
        startingWordPattern = r"[a-zA-z]+"
        firstwordMember = re.match(startingWordPattern, line)
        if firstwordMember != None:
            print(firstwordMember.group())

    for index, linex in enumerate(log.splitlines()):
        if error_pattern.search(linex):
            print("Error on line:", index+1)

main()