
def get_book_opinions(ratings, books):
    """
    Calculate rating statistics for books with at least 500 ratings.

    Parameters:
        ratings (DataFrame): Dataset containing user ratings.
        books (DataFrame): Dataset containing book information.

    Returns:
        DataFrame: Book titles, average ratings, standard
        deviations and rating counts.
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
