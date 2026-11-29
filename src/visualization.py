
import matplotlib.pyplot as plt


def plot_popular_books(top_books):
    """
    Create a bar chart of the most popular books.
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
    Show the relationship between popularity and average rating.
    """

    plt.figure(figsize=(8, 5))

    plt.scatter(
        books["ratings_count"],
        books["average_rating"]
    )

    plt.xlabel("Number of Ratings")
    plt.ylabel("Average Rating")
    plt.title("Popularity and Average Rating")

    plt.show()
