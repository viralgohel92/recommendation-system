import pandas as pd 

def load_movies():
    movies = pd.read_csv("data/movies.csv",sep="::",engine="python",encoding="latin-1",names=["movieId","title","genres"])

    return movies

def load_rating():
    ratings = pd.read_csv("data/ratings.csv",sep="::",engine="python",encoding="latin-1",names=["userId","movieId","rating","timestamp"])

    return ratings
