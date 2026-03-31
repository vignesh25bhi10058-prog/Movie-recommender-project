

DIVIDER = "=" * 60
THIN    = "-" * 60


def print_header(title):
    print(f"\n{DIVIDER}")
    print(f"  {title}")
    print(DIVIDER)


def print_movie(movie, index=None, show_score=False, score=None):
    
    prefix = f"  {index}. " if index is not None else "  "
    print(f"{prefix}{movie['title']} ({movie['year']})")
    print(f"      Genres : {movie['genres']}")
    print(f"      Rating : {movie['rating']}/10")
    if show_score and score is not None:
        print(f"      Match  : {score * 100:.1f}%")
    print()


def print_movie_list(movies_with_scores, label="Recommendations", show_score=True):
    
    print_header(label)
    if not movies_with_scores:
        print("  No results found.\n")
        return
    for i, (movie, score) in enumerate(movies_with_scores, start=1):
        print_movie(movie, index=i, show_score=show_score, score=score)


def print_top_rated(movies, label="Top Rated Movies"):
    
    print_header(label)
    if not movies:
        print("  No results found.\n")
        return
    for i, movie in enumerate(movies, start=1):
        print_movie(movie, index=i)


def print_genres(genre_list):
    
    print_header("Available Genres")
    cols = 3
    for i, genre in enumerate(genre_list, start=1):
        end = "\n" if i % cols == 0 else ""
        print(f"  {i:>2}. {genre:<22}", end=end)
    if len(genre_list) % cols != 0:
        print()
    print()
