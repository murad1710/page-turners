
import pandas as pd
from pathlib import Path


def load_data():
    """
    Load all required datasets from the data/raw folder.

    Returns:
        tuple: Four DataFrames containing books, ratings,
        book tags and tags data.

    Raises:
        FileNotFoundError: If one or more required files
        are missing from the raw data folder.
    """

    project_folder = Path(__file__).resolve().parent.parent
    data_folder = project_folder / "data" / "raw"

    required_files = [
        "books.csv",
        "ratings.csv",
        "book_tags.csv",
        "tags.csv"
    ]

    missing_files = [
        file for file in required_files
        if not (data_folder / file).exists()
    ]

    if missing_files:
        raise FileNotFoundError(
            f"Missing dataset files: {missing_files}"
        )

    books = pd.read_csv(data_folder / "books.csv")
    ratings = pd.read_csv(data_folder / "ratings.csv")
    book_tags = pd.read_csv(data_folder / "book_tags.csv")
    tags = pd.read_csv(data_folder / "tags.csv")

    return books, ratings, book_tags, tags
