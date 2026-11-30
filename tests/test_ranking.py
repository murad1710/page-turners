
import pandas as pd

from src.ranking import get_popular_books
from src.preprocessing import clean_data
from src.analysis import get_book_opinions


def test_get_popular_books():
    books = pd.DataFrame({
        "title": ["Book A", "Book B", "Book C"],
        "authors": ["Author A", "Author B", "Author C"],
        "ratings_count": [100, 300, 200],
        "average_rating": [4.1, 4.5, 4.2]
    })

    result = get_popular_books(books, n=2)

    assert len(result) == 2
    assert result.iloc[0]["title"] == "Book B"
    assert result.iloc[1]["title"] == "Book C"


def test_clean_data_removes_duplicates():
    books = pd.DataFrame({"book_id": [1, 2]})
    ratings = pd.DataFrame({"rating": [4, 5]})
    book_tags = pd.DataFrame({
        "book_id": [1, 1, 2],
        "tag_id": [10, 10, 20]
    })
    tags = pd.DataFrame({"tag_id": [10, 20]})

    result = clean_data(books, ratings, book_tags, tags)

    assert len(result[2]) == 2
    assert len(book_tags) == 3


def test_get_book_opinions():
    ratings = pd.DataFrame({
        "book_id": [1] * 500 + [2] * 499,
        "rating": [4] * 500 + [5] * 499
    })

    books = pd.DataFrame({
        "book_id": [1, 2],
        "title": ["Book A", "Book B"]
    })

    result = get_book_opinions(ratings, books)

    assert len(result) == 1
    assert result.iloc[0]["title"] == "Book A"
    assert result.iloc[0]["count"] == 500
