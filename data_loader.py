

import csv
import os


def load_movies(filepath="data/movies.csv"):
    
    movies = []
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Dataset not found at: {filepath}")

    with open(filepath, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["movie_id"] = int(row["movie_id"])
            row["rating"] = float(row["rating"])
            row["year"] = int(row["year"])
            row["genres_list"] = [g.strip() for g in row["genres"].split("|")]
            movies.append(row)

    return movies


def get_all_genres(movies):
    
    genres = set()
    for movie in movies:
        genres.update(movie["genres_list"])
    return sorted(genres)


def get_movie_by_id(movies, movie_id):
    
    for movie in movies:
        if movie["movie_id"] == movie_id:
            return movie
    return None


def search_movies_by_title(movies, query):
    
    query_lower = query.lower()
    return [m for m in movies if query_lower in m["title"].lower()]
