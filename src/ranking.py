
def get_popular_books(books, n=10):
    """
    Return the most popular books based on ratings count.
    """

    popular_books = books.sort_values(
        by="ratings_count",
        ascending=False
    )

    return popular_books[
        ["title", "authors", "ratings_count", "average_rating"]
    ].head(n)
