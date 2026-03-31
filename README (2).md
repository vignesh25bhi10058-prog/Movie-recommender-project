# 🎬 Movie Recommender System

A Content-Based Movie Recommendation System built in Python using **TF-IDF genre vectors** and **Cosine Similarity** — core concepts from the Fundamentals of AI and ML course.

---

## 📌 What It Does

Given a movie you like (or genres you enjoy), the system recommends other movies you're likely to enjoy — with no external API or internet required.

**Three recommendation modes:**
1. **By Movie** — Find movies similar to one you already like
2. **By Genre** — Tell the system your favourite genres and get tailored picks
3. **Top Rated** — Browse the highest-rated movies, filtered by genre or year

---

## 🧠 How It Works (ML Concepts Used)

| Concept | Application |
|---|---|
| **TF-IDF Vectorization** | Each movie is encoded as a weighted genre vector |
| **Cosine Similarity** | Measures how "similar" two movies are in genre-space |
| **Content-Based Filtering** | Recommendations based on movie features, not user history |

**Pipeline:**
```
Raw CSV Data
    → Genre Feature Extraction
    → TF-IDF Weighting
    → Cosine Similarity Matrix (50×50)
    → Ranked Recommendations
```

---

## 📁 Project Structure

```
movie-recommender/
│
├── main.py              # Entry point — interactive CLI
├── recommender.py       # Core ML logic (TF-IDF, cosine similarity, recommendation functions)
├── data_loader.py       # CSV loading and search utilities
├── display.py           # Terminal formatting helpers
├── test_recommender.py  # 37 unit tests (zero external dependencies)
│
└── data/
    └── movies.csv       # Dataset: 50 curated movies with genres and IMDb ratings
```

---

## ⚙️ Setup & Installation

### Requirements
- Python 3.7 or higher
- No external libraries required — uses only the Python standard library

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/movie-recommender.git
cd movie-recommender

# 2. Run the application
python main.py

# 3. (Optional) Run the test suite
python test_recommender.py
```

That's it. No `pip install` needed.

---

## 🚀 Usage

When you run `python main.py`, you'll see an interactive menu:

```
============================================================
   🎬  Movie Recommender System
       Content-Based Filtering with Cosine Similarity
============================================================

  [1] Recommend movies similar to one I like
  [2] Recommend movies by genre preferences
  [3] Browse top-rated movies
  [4] Search movies by title
  [5] Exit
```

### Example — Recommend by Movie

```
Enter a movie title to search: Inception
Min IMDb rating: 7.5
How many recommendations? 5

  Because you liked: Inception
  1. The Matrix (1999)       | Genres: Action|Sci-Fi        | Rating: 8.7 | Match: 95.2%
  2. Interstellar (2014)     | Genres: Adventure|Drama|Sci-Fi| Rating: 8.6 | Match: 91.1%
  ...
```

### Example — Recommend by Genre

```
Enter genre numbers: 3 7       ← (Crime + Drama)
Min IMDb rating: 8.0
How many recommendations? 5

  1. The Godfather (1972)    | Rating: 9.2 | Match: 100%
  2. Goodfellas (1990)       | Rating: 8.7 | Match: 98.4%
  ...
```

---

## 🧪 Tests

```bash
python test_recommender.py
```

```
  ✅  Dataset loads without error
  ✅  Identical vectors → similarity 1.0
  ✅  Orthogonal vectors → similarity 0.0
  ✅  Similarity matrix is symmetric
  ✅  Min rating filter works
  ... (37 tests total)

  🎉  All tests passed!
```

---

## 📊 Dataset

`data/movies.csv` contains 50 hand-curated movies spanning multiple decades and genres:

| Field | Description |
|---|---|
| `movie_id` | Unique identifier |
| `title` | Movie title |
| `genres` | Pipe-separated genre tags (e.g. `Action\|Sci-Fi`) |
| `rating` | IMDb rating (0–10) |
| `year` | Release year |

Genres covered: Action, Adventure, Animation, Biography, Comedy, Crime, Drama, Family, Fantasy, History, Horror, Music, Mystery, Romance, Sci-Fi, Thriller, War

---

## 🔮 Possible Extensions

- Add user ratings to implement **Collaborative Filtering**
- Integrate a real dataset (e.g. MovieLens) for thousands of movies
- Add a **web interface** using Flask or Streamlit
- Incorporate **plot synopsis** via NLP (TF-IDF on text)

---

## 👤 Author

Made as part of the **Fundamentals of AI and ML** BYOP capstone project.
