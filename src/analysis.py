
def get_book_opinions(ratings, books):
    """
    Calculate rating statistics for each book.
    """

    opinions = ratings.groupby("book_id")["rating"].agg(
        ["mean", "std", "count"]
    )

    opinions = opinions.reset_index()

    opinions = opinions.merge(
        books[["book_id", "title"]],
        on="book_id"
    )

    opinions = opinions[opinions["count"] >= 500]

    return opinions
