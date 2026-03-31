
from data_loader import load_movies, get_all_genres, search_movies_by_title
from recommender import (
    build_tfidf_vectors,
    build_similarity_matrix,
    recommend_by_movie,
    recommend_by_genres,
    recommend_top_rated,
)
from display import (
    print_header,
    print_movie,
    print_movie_list,
    print_top_rated,
    print_genres,
    DIVIDER,
    THIN,
)



def get_int(prompt, min_val=None, max_val=None):
    while True:
        try:
            val = int(input(prompt).strip())
            if min_val is not None and val < min_val:
                print(f"  Please enter a value >= {min_val}")
                continue
            if max_val is not None and val > max_val:
                print(f"  Please enter a value <= {max_val}")
                continue
            return val
        except ValueError:
            print("  Invalid input. Please enter a number.")


def get_float(prompt, min_val=0.0, max_val=10.0):
    while True:
        try:
            val = float(input(prompt).strip())
            if not (min_val <= val <= max_val):
                print(f"  Please enter a value between {min_val} and {max_val}.")
                continue
            return val
        except ValueError:
            print("  Invalid input. Please enter a decimal number.")




def feature_recommend_by_movie(movies, sim_matrix):
    print_header("Recommend by Movie Title")
    query = input("  Enter a movie title to search: ").strip()
    if not query:
        print("  No input provided.")
        return

    results = search_movies_by_title(movies, query)
    if not results:
        print(f"  No movies found matching '{query}'.")
        return

    print(f"\n  Found {len(results)} result(s):\n")
    for i, movie in enumerate(results, start=1):
        print_movie(movie, index=i)

    if len(results) > 1:
        choice = get_int("  Select a movie number: ", 1, len(results))
        selected = results[choice - 1]
    else:
        selected = results[0]

    min_rating = get_float("  Minimum IMDb rating filter (0-10, press Enter for 0): "
                           if False else "  Min IMDb rating (e.g. 7.0, or 0 for no filter): ",
                           0.0, 10.0)
    top_n = get_int("  How many recommendations? (1-20): ", 1, 20)

    recs = recommend_by_movie(
        selected["movie_id"], movies, sim_matrix,
        top_n=top_n, min_rating=min_rating
    )

    label = f"Because you liked: {selected['title']}"
    print_movie_list(recs, label=label, show_score=True)




def feature_recommend_by_genres(movies, genre_list, vectors):
    print_header("Recommend by Genre Preferences")
    print_genres(genre_list)

    raw = input("  Enter genre numbers (e.g. 1 3 7): ").strip()
    if not raw:
        print("  No genres selected.")
        return

    selected_genres = []
    for token in raw.split():
        try:
            idx = int(token) - 1
            if 0 <= idx < len(genre_list):
                selected_genres.append(genre_list[idx])
            else:
                print(f"  Skipping out-of-range number: {token}")
        except ValueError:
            print(f"  Skipping invalid input: {token}")

    if not selected_genres:
        print("  No valid genres selected.")
        return

    print(f"\n  Selected genres: {', '.join(selected_genres)}")
    min_rating = get_float("  Min IMDb rating (e.g. 7.0, or 0 for no filter): ", 0.0, 10.0)
    top_n = get_int("  How many recommendations? (1-20): ", 1, 20)

    recs = recommend_by_genres(
        selected_genres, movies, vectors, genre_list,
        top_n=top_n, min_rating=min_rating
    )

    label = f"Top picks for genres: {', '.join(selected_genres)}"
    print_movie_list(recs, label=label, show_score=True)




def feature_top_rated(movies, genre_list):
    print_header("Browse Top-Rated Movies")

    filter_genre = input("  Filter by genre? (press Enter to skip): ").strip()
    if filter_genre and filter_genre not in genre_list:
        # Case-insensitive match
        match = next((g for g in genre_list if g.lower() == filter_genre.lower()), None)
        if not match:
            print(f"  Genre '{filter_genre}' not found. Showing all genres.")
            filter_genre = None
        else:
            filter_genre = match

    year_input = input("  Show movies from year (press Enter to skip): ").strip()
    min_year = int(year_input) if year_input.isdigit() else None

    top_n = get_int("  How many results? (1-50): ", 1, 50)

    recs = recommend_top_rated(
        movies,
        genre_filter=filter_genre if filter_genre else None,
        top_n=top_n,
        min_year=min_year
    )

    label = "Top Rated Movies"
    if filter_genre:
        label += f" — Genre: {filter_genre}"
    if min_year:
        label += f" — Since {min_year}"

    print_top_rated(recs, label=label)



def feature_search(movies):
    print_header("Search Movies")
    query = input("  Enter search term: ").strip()
    if not query:
        print("  No input provided.")
        return

    results = search_movies_by_title(movies, query)
    if not results:
        print(f"  No movies found matching '{query}'.")
    else:
        print(f"\n  Found {len(results)} result(s):\n")
        for i, movie in enumerate(results, start=1):
            print_movie(movie, index=i)




MENU = """
  [1] Recommend movies similar to one I like
  [2] Recommend movies by genre preferences
  [3] Browse top-rated movies
  [4] Search movies by title
  [5] Exit
"""


def main():
    print(f"\n{DIVIDER}")
    print("    Movie Recommender System")
    print("       Content-Based Filtering with Cosine Similarity")
    print(DIVIDER)
    print("  Loading data and building recommendation model...", end=" ")

    # Load and preprocess
    movies = load_movies()
    genre_list, vectors = build_tfidf_vectors(movies)
    sim_matrix = build_similarity_matrix(movies, vectors)

    print(f"Done! ({len(movies)} movies loaded)\n")

    # Main loop
    while True:
        print(THIN)
        print("  MAIN MENU")
        print(THIN)
        print(MENU)

        choice = input("  Your choice: ").strip()

        if choice == "1":
            feature_recommend_by_movie(movies, sim_matrix)
        elif choice == "2":
            feature_recommend_by_genres(movies, genre_list, vectors)
        elif choice == "3":
            feature_top_rated(movies, genre_list)
        elif choice == "4":
            feature_search(movies)
        elif choice == "5":
            print("\n  Thanks for using Movie Recommender! Goodbye.\n")
            break
        else:
            print("  Invalid choice. Please select 1–5.")


if __name__ == "__main__":
    main()
