
def clean_data(books, ratings, book_tags, tags):
    """
    Clean the project datasets.
    """

    books = books.copy()
    ratings = ratings.copy()
    book_tags = book_tags.copy()
    tags = tags.copy()

    book_tags = book_tags.drop_duplicates()

    return books, ratings, book_tags, tags
