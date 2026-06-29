def get_return_book(books: list, is_available):
    return list(filter(lambda book: book["is_available"] if is_available else not book["is_available"], books))
