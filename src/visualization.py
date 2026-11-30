
import matplotlib.pyplot as plt


def plot_popular_books(top_books):
    """
    Create a horizontal bar chart of the most popular books.

    Parameters:
        top_books (DataFrame): Dataset containing book titles
        and their ratings counts.

    Returns:
        None: Displays a bar chart.
    """

    plt.figure(figsize=(10, 6))

    plt.barh(
        top_books["title"],
        top_books["ratings_count"]
    )

    plt.xlabel("Number of Ratings")
    plt.ylabel("Book Title")
    plt.title("Top 10 Most Popular Books")

    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.show()



def plot_popularity_rating(books):
    """
    Create a scatter plot showing the relationship between
    book popularity and average rating.

    Parameters:
        books (DataFrame): Dataset containing ratings counts
        and average ratings for books.

    Returns:
        None: Displays a scatter plot.
    """

    plt.figure(figsize=(8, 5))

    plt.scatter(
        books["ratings_count"],
        books["average_rating"],
        alpha=0.3
    )

    plt.xscale("log")
    plt.xlabel("Number of Ratings (log scale)")
    plt.ylabel("Average Rating")
    plt.title("Popularity and Average Rating")

    plt.tight_layout()
    plt.show()
