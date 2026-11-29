
import pandas as pd
from src.ranking import get_popular_books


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
