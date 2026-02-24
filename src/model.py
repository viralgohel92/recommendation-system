import pandas as pd 
from sklearn.metrics.pairwise import cosine_similarity

def create_user_movie_matrix(df):

    user_movie_matrix = df.pivot_table(
        index="title",
        columns="userId",
        values="rating")
    
    user_movie_matrix = user_movie_matrix.fillna(0)

    return user_movie_matrix


def compute_similarity(user_movie_matrix):
    
    # movies must be compared with movie 
    movie_similarity = cosine_similarity(user_movie_matrix)

    return movie_similarity
