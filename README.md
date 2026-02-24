# 🎬 Movie Recommendation System

### Item-Based Collaborative Filtering using Cosine Similarity

---

## 📌 Problem Statement

Build a movie recommendation system that suggests similar movies based on user rating behavior.

Instead of predicting ratings, this system identifies movies that attract similar audiences using collaborative filtering.

---

## 🧠 Approach

This project implements **Item-Based Collaborative Filtering (Memory-Based)**.

### Pipeline

1. Load movie and rating datasets
2. Merge datasets using `movieId`
3. Filter sparse data

   * Remove movies with very few ratings
   * Remove inactive users
4. Create User–Movie Utility Matrix (pivot table)
5. Replace missing values with 0 (no interaction)
6. Compute cosine similarity between movie vectors
7. Retrieve top-N similar movies with similarity scores

---

## 📊 Dataset After Filtering

| Metric             |   Value |
| ------------------ | ------: |
| Active Users       |   3,260 |
| Movies Considered  |   2,984 |
| Total Interactions | 385,682 |

Filtering reduces sparsity and improves similarity quality.

---

## 🔢 Core Concept

Each movie is represented as a vector of user ratings.

Example:

```
Interstellar → [5, 4, 0, 5, 0, ...]
Inception    → [5, 5, 0, 4, 0, ...]
```

Similarity is computed using **Cosine Similarity**:

cos(θ) = (A · B) / (||A|| × ||B||)

**Similarity Range**

* **1.0** → Identical audience taste
* **0.7–0.9** → Strong similarity
* **0.4–0.7** → Moderate similarity
* **< 0.4** → Weak similarity

---

## 🗂 Project Structure

```
recommendation_project/
│
├── data/
│   ├── movies.csv
│   └── ratings.csv
│
├── src/
│   ├── load_data.py
│   ├── preprocess.py
│   ├── model.py
│   └── recommend.py
│
├── main.py
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run

```bash
pip install -r requirements.txt
python main.py
```

Then enter a movie name (partial names supported), e.g.:

```
matrix
toy story
dark knight
```

---

## 📈 Sample Output

```
Recommended Movies:
Toy Story 2 (1999) | similarity: 0.684
Toy Story 3 (2010) | similarity: 0.586
Monsters, Inc. (2001) | similarity: 0.362
```

---

## ⚠ Limitations

* No per-user personalization
* Cold start problem (new users/movies)
* Does not predict ratings
* Does not adjust for user rating bias
* Memory-based approach (no learned model)

---

## 🔮 Possible Improvements

* Adjusted cosine similarity (mean-centering ratings)
* Matrix Factorization (SVD/ALS)
* Hybrid recommender (ratings + genre/content)
* User-based collaborative filtering
* Web UI (Streamlit)
* Offline evaluation (precision@k, recall@k)

---

## 🛠 Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn

---

## 📚 Key Concepts Demonstrated

* Sparse matrix handling
* Data filtering for sparsity reduction
* Vector similarity computation
* Item-based collaborative filtering
* Explainable recommendations (similarity scores)

---

This project demonstrates how real-world recommender systems operate using vector similarity rather than traditional supervised learning.
