

import sys
import math


passed = 0
failed = 0

def test(name, condition):
    global passed, failed
    if condition:
        print(f"  ✅  {name}")
        passed += 1
    else:
        print(f"  ❌  FAIL: {name}")
        failed += 1

def section(title):
    print(f"\n{'─'*50}")
    print(f"  {title}")
    print('─'*50)



sys.path.insert(0, ".")

from data_loader import load_movies, get_all_genres, search_movies_by_title, get_movie_by_id
from recommender import (
    build_genre_vectors,
    build_tfidf_vectors,
    build_similarity_matrix,
    cosine_similarity,
    recommend_by_movie,
    recommend_by_genres,
    recommend_top_rated,
)



section("Data Loader Tests")

movies = load_movies()
test("Dataset loads without error",             len(movies) > 0)
test("Movies have required keys",               all(
    k in movies[0] for k in ["movie_id", "title", "genres", "rating", "year", "genres_list"]
))
test("Movie IDs are integers",                  all(isinstance(m["movie_id"], int) for m in movies))
test("Ratings are floats",                      all(isinstance(m["rating"], float) for m in movies))
test("Genres list is populated",                all(len(m["genres_list"]) > 0 for m in movies))
test("50 movies in dataset",                    len(movies) == 50)

genres = get_all_genres(movies)
test("get_all_genres returns non-empty list",   len(genres) > 0)
test("Genres are sorted",                       genres == sorted(genres))

test("Search by title finds 'Dark Knight'",     len(search_movies_by_title(movies, "Dark Knight")) > 0)
test("Search is case-insensitive",              len(search_movies_by_title(movies, "dark knight")) > 0)
test("Search returns empty for no match",       search_movies_by_title(movies, "xyzxyzxyz") == [])

m = get_movie_by_id(movies, 1)
test("get_movie_by_id finds movie 1",           m is not None and m["title"] == "The Dark Knight")
test("get_movie_by_id returns None for bad ID", get_movie_by_id(movies, 9999) is None)



section("Cosine Similarity Tests")

test("Identical vectors → similarity 1.0",      abs(cosine_similarity([1,0,1], [1,0,1]) - 1.0) < 1e-9)
test("Orthogonal vectors → similarity 0.0",     abs(cosine_similarity([1,0], [0,1]) - 0.0) < 1e-9)
test("Zero vector → similarity 0.0",            cosine_similarity([0,0,0], [1,1,1]) == 0.0)
test("Partial overlap is between 0 and 1",
     0 < cosine_similarity([1,1,0], [1,0,1]) < 1.0)



section("Feature Vector Tests")

genre_list_bin, vectors_bin = build_genre_vectors(movies)
test("Binary vectors built for all movies",     len(vectors_bin) == len(movies))
test("Vector length equals number of genres",
     len(vectors_bin[1]) == len(genre_list_bin))
test("Binary vector values are 0 or 1",
     all(v in (0, 1) for vec in vectors_bin.values() for v in vec))

genre_list_tf, vectors_tf = build_tfidf_vectors(movies)
test("TF-IDF vectors built for all movies",     len(vectors_tf) == len(movies))
test("TF-IDF vector is non-negative",
     all(v >= 0 for vec in vectors_tf.values() for v in vec))



section("Similarity Matrix Tests")

sim = build_similarity_matrix(movies, vectors_tf)
test("Similarity matrix has all movie IDs",     all(m["movie_id"] in sim for m in movies))
test("Self-similarity is 1.0",
     all(abs(sim[m["movie_id"]][m["movie_id"]] - 1.0) < 1e-9 for m in movies))
test("Matrix is symmetric",
     abs(sim[1][2] - sim[2][1]) < 1e-9)
test("Similarity values in [0, 1]",
     all(-1e-9 <= v <= 1.0 + 1e-9 for row in sim.values() for v in row.values()))



section("Recommendation Tests")

recs = recommend_by_movie(1, movies, sim, top_n=5)
test("Recommend by movie returns 5 results",           len(recs) == 5)
test("Seed movie not in its own recommendations",
     all(m["movie_id"] != 1 for m, _ in recs))
test("Scores are in descending order",
     all(recs[i][1] >= recs[i+1][1] for i in range(len(recs)-1)))

recs_filtered = recommend_by_movie(1, movies, sim, top_n=5, min_rating=9.0)
test("Min rating filter works",
     all(m["rating"] >= 9.0 for m, _ in recs_filtered))

recs_genre = recommend_by_genres(["Action", "Sci-Fi"], movies, vectors_tf, genre_list_tf, top_n=5)
test("Recommend by genres returns 5 results",          len(recs_genre) == 5)
test("Genre recs scores in descending order",
     all(recs_genre[i][1] >= recs_genre[i+1][1] for i in range(len(recs_genre)-1)))

top = recommend_top_rated(movies, top_n=10)
test("Top rated returns 10 results",                   len(top) == 10)
test("Top rated is sorted by rating",
     all(top[i]["rating"] >= top[i+1]["rating"] for i in range(len(top)-1)))

top_drama = recommend_top_rated(movies, genre_filter="Drama", top_n=5)
test("Genre filter in top_rated works",
     all("Drama" in m["genres_list"] for m in top_drama))

top_recent = recommend_top_rated(movies, min_year=2010, top_n=10)
test("Year filter in top_rated works",
     all(m["year"] >= 2010 for m in top_recent))

recs_bad = recommend_by_movie(9999, movies, sim, top_n=5)
test("Unknown movie ID returns empty list",            recs_bad == [])


print(f"\n{'='*50}")
print(f"  Results: {passed} passed, {failed} failed out of {passed+failed} tests")
print('='*50)

if failed == 0:
    print("   All tests passed!")
else:
    print(f"    {failed} test(s) failed. Review output above.")
    sys.exit(1)
