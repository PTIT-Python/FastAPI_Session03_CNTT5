from lib import *

# def get_year(book):
#     return book["year"]

# books.sort(key=get_year)

print(max(books, key=lambda book: book["year"]))
