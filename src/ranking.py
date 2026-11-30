
def get_popular_books(books, n=10):
    """
    Return the most popular books based on ratings count.

    Parameters:
        books (DataFrame): Book dataset.
        n (int): Number of books to return. Default is 10.

    Returns:
        DataFrame: The top n books sorted by ratings count.
    """

    popular_books = books.sort_values(
        by="ratings_count",
        ascending=False
    )

    return popular_books[
        ["title", "authors", "ratings_count", "average_rating"]
    ].head(n)
