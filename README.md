# Page Turners: What Makes a Book Popular and Highly Rated?

## Project Description

Page Turners is a data analysis project based on the Goodbooks-10k dataset.

The main goal of this project is to explore book popularity, reader ratings, authors, publication years, and book tags.

The project also investigates whether popular books receive higher ratings and whether readers agree with each other when rating books.

## Research Questions

- Which books are the most popular?
- Is there a relationship between popularity and average rating?
- How does publication year relate to book ratings?
- Which authors receive the highest ratings?
- Which selected book tags have higher average ratings?
- Which books show the greatest differences in reader opinions?

## Dataset

This project uses the Goodbooks-10k dataset.

The project uses four CSV files:

- `books.csv`
- `ratings.csv`
- `book_tags.csv`
- `tags.csv`

The original dataset contains information about approximately 10,000 books and almost 6 million user ratings.

Dataset source: https://github.com/zygmuntz/goodbooks-10k

After downloading the dataset, place the CSV files inside the `data/raw/` folder.

## Technologies and Libraries

The project uses:

- Python
- Pandas
- NumPy
- SciPy
- Matplotlib
- Seaborn
- Jupyter Notebook
- Pytest

## Project Structure

```text
page-turners/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── exploration.ipynb
│   └── final_project.ipynb
│
├── src/
│   ├── analysis.py
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── ranking.py
│   └── visualization.py
│
├── tests/
│   └── test_ranking.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## How to Run the Project

1. Clone or download the project repository.
2. Create the required data folder if it does not exist:

```bash
mkdir data\raw
```

3. Download the dataset and place the four CSV files inside `data/raw/`.
4. Create a virtual environment:

```bash
py -3.13 -m venv .venv
```

5. Install the required libraries:

```bash
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

6. Open `notebooks/final_project.ipynb` in Jupyter Notebook or VS Code.
7. Run the notebook cells from top to bottom.

## Run Tests

To run the project tests, use:

```bash
.venv\Scripts\python.exe -m pytest
```

## Main Findings

- The Hunger Games is the most popular book in the dataset.
- Popularity and average rating have a very weak positive relationship.
- Bill Watterson has the highest average rating among authors with at least five books.
- Fantasy has the highest average rating among the selected tags, although differences between tags are small.
- Publication year shows a very weak relationship with average ratings.
- Reader disagreement differs considerably between books.

## Limitations

- The analysis is limited to the Goodbooks-10k dataset.
- Some book information contains missing values.
- Goodreads tags do not represent a complete or exclusive genre classification. Some tags overlap, and differences in average ratings are small.
- For books with multiple authors, only the first listed author is considered in the author analysis.
- Some analyses use minimum book-count or rating-count thresholds.
- The average ratings and rating counts in `books.csv` represent Goodreads aggregate statistics, while reader disagreement is calculated from the ratings available in `ratings.csv`. Therefore, these analyses are based on different data sources and may not represent exactly the same group of readers.
- The publication