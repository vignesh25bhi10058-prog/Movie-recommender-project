

import math
from collections import defaultdict


def build_genre_vectors(movies):
    
    all_genres = sorted(set(
        genre for movie in movies for genre in movie["genres_list"]
    ))

    # Build binary genre vector per movie
    vectors = {}
    for movie in movies:
        vec = [1 if genre in movie["genres_list"] else 0 for genre in all_genres]
        vectors[movie["movie_id"]] = vec

    return all_genres, vectors


def build_tfidf_vectors(movies):
    
    N = len(movies)
    all_genres = sorted(set(
        genre for movie in movies for genre in movie["genres_list"]
    ))

    
    df = defaultdict(int)
    for movie in movies:
        for genre in movie["genres_list"]:
            df[genre] += 1

    # IDF score per genre
    idf = {genre: math.log(N / (df[genre] + 1)) for genre in all_genres}

    # Build TF-IDF vector per movie
    vectors = {}
    for movie in movies:
        vec = []
        for genre in all_genres:
            tf = 1 if genre in movie["genres_list"] else 0
            vec.append(tf * idf[genre])
        vectors[movie["movie_id"]] = vec

    return all_genres, vectors




def cosine_similarity(vec_a, vec_b):
    
    dot = sum(a * b for a, b in zip(vec_a, vec_b))
    mag_a = math.sqrt(sum(a ** 2 for a in vec_a))
    mag_b = math.sqrt(sum(b ** 2 for b in vec_b))
    if mag_a == 0 or mag_b == 0:
        return 0.0
    return dot / (mag_a * mag_b)


def build_similarity_matrix(movies, vectors):
    
    ids = [m["movie_id"] for m in movies]
    sim_matrix = defaultdict(dict)

    for i, id_a in enumerate(ids):
        for j, id_b in enumerate(ids):
            if id_a == id_b:
                sim_matrix[id_a][id_b] = 1.0
            elif id_b not in sim_matrix[id_a]:
                score = cosine_similarity(vectors[id_a], vectors[id_b])
                sim_matrix[id_a][id_b] = score
                sim_matrix[id_b][id_a] = score  # symmetric

    return sim_matrix



def recommend_by_movie(movie_id, movies, sim_matrix, top_n=5, min_rating=0.0):
    
    if movie_id not in sim_matrix:
        return []

    scores = sim_matrix[movie_id]
    movie_lookup = {m["movie_id"]: m for m in movies}

    results = []
    for other_id, score in scores.items():
        if other_id == movie_id:
            continue
        movie = movie_lookup[other_id]
        if movie["rating"] >= min_rating:
            results.append((movie, score))

    # Sort by similarity, then by rating as tiebreaker
    results.sort(key=lambda x: (x[1], x[0]["rating"]), reverse=True)
    return results[:top_n]


def recommend_by_genres(selected_genres, movies, vectors, genre_list, top_n=5, min_rating=0.0):
    
    pref_vec = [1 if genre in selected_genres else 0 for genre in genre_list]

    results = []
    for movie in movies:
        if movie["rating"] < min_rating:
            continue
        movie_vec = vectors[movie["movie_id"]]
        score = cosine_similarity(pref_vec, movie_vec)
        results.append((movie, score))

    results.sort(key=lambda x: (x[1], x[0]["rating"]), reverse=True)
    return results[:top_n]


def recommend_top_rated(movies, genre_filter=None, top_n=10, min_year=None):
   
    filtered = movies

    if genre_filter:
        filtered = [m for m in filtered if genre_filter in m["genres_list"]]

    if min_year:
        filtered = [m for m in filtered if m["year"] >= min_year]

    filtered.sort(key=lambda m: m["rating"], reverse=True)
    return filtered[:top_n]
