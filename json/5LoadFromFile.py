import json

def main():
    with open("books.json", "r") as booksJsonFile:
        booksList = json.load(booksJsonFile)

    for book in booksList:
        print(f"Title: {book["title"]}, Author: {book["author"]}, Year: {book["year"]}")

    print("Number of books:", len(booksList))
main()