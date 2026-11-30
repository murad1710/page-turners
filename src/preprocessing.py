
def clean_data(books, ratings, book_tags, tags):
    """
    Clean the project datasets by removing duplicate rows.

    Parameters:
        books (DataFrame): Books dataset.
        ratings (DataFrame): Ratings dataset.
        book_tags (DataFrame): Book tags dataset.
        tags (DataFrame): Tags dataset.

    Returns:
        tuple: Four cleaned DataFrames.
    """

    books = books.copy()
    ratings = ratings.copy()
    book_tags = book_tags.copy()
    tags = tags.copy()

    book_tags = book_tags.drop_duplicates()

    return books, ratings, book_tags, tags
