import re 

text = "Dates: 01/12/2026, 25/03/2027, 09/07/2028"

def main():
    datePattern = r"(\d{2})/(\d{2})/(\d{4})" # this means 2 digits for day, 2 for month, 4 for year. NOT for 3414/213123/1231231 (invalid)
    AllDates = re.findall(datePattern, text)
    for day, month, year in AllDates:
        print(f"Day: {day}, Month: {month}, Year: {year}.")

    FirstDate = re.search(datePattern, text)
    if FirstDate:
        print("First date:", FirstDate.groups())

    print("Dates as a list:", AllDates)
    
main()