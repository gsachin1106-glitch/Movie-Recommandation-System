# ==========================================
# MOVIE RECOMMENDATION SYSTEM
# Content-Based Filtering using Python
# ==========================================

# INSTALL REQUIRED LIBRARIES:
# pip install pandas scikit-learn

# ------------------------------------------
# IMPORT LIBRARIES
# ------------------------------------------

import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ------------------------------------------
# MOVIE DATASET
# ------------------------------------------

data = {
    'Movie': [
        'Inception',
        'Interstellar',
        'The Dark Knight',
        'Avengers Endgame',
        'Titanic',
        'Avatar',
        'John Wick',
        'The Matrix',
        'Iron Man',
        'Doctor Strange'
    ],

    'Genre': [
        'Sci-Fi Thriller',
        'Sci-Fi Space',
        'Action Crime',
        'Action Superhero',
        'Romance Drama',
        'Sci-Fi Adventure',
        'Action Thriller',
        'Sci-Fi Action',
        'Action Superhero',
        'Fantasy Superhero'
    ]
}

# Create DataFrame
df = pd.DataFrame(data)

# ------------------------------------------
# CONVERT TEXT DATA INTO VECTORS
# ------------------------------------------

cv = CountVectorizer()

count_matrix = cv.fit_transform(df['Genre'])

# ------------------------------------------
# CALCULATE SIMILARITY
# ------------------------------------------

similarity = cosine_similarity(count_matrix)

# ------------------------------------------
# RECOMMENDATION FUNCTION
# ------------------------------------------

def recommend(movie_name):

    movie_name = movie_name.lower()

    # Find movie index
    movie_index = None

    for index, movie in enumerate(df['Movie']):

        if movie.lower() == movie_name:
            movie_index = index
            break

    # If movie not found
    if movie_index is None:
        print("Movie not found in database.")
        return

    # Get similarity scores
    scores = list(enumerate(similarity[movie_index]))

    # Sort movies by similarity
    sorted_scores = sorted(
        scores,
        key=lambda x: x[1],
        reverse=True
    )

    print("\nRecommended Movies:\n")

    count = 0

    for movie in sorted_scores:

        movie_title = df.iloc[movie[0]]['Movie']

        # Skip same movie
        if movie_title.lower() != movie_name:

            print(movie_title)

            count += 1

        # Show top 5 recommendations
        if count == 5:
            break

# ------------------------------------------
# USER INPUT
# ------------------------------------------

print("===== MOVIE RECOMMENDATION SYSTEM =====")

movie = input("Enter a movie name: ")

recommend(movie)