import pandas as pd 

def merge_dataset(movies ,ratings):
    df = pd.merge(ratings,movies,on="movieId")
    return df 

def clean_titles(df):
    df['title'] = df['title'].str.encode('latin-1').str.decode('utf-8', errors='ignore')
    return df

def filter_data(df,min_movie_ratings = 50,min_user_ratings = 50):
   
    #count ratings per movie
    movie_counts = df['title'].value_counts()

    # keep movies with enough ratings 
    df = df[df['title'].isin(movie_counts[movie_counts >= min_movie_ratings].index)]

    #count ratings per users
    user_counts = df['userId'].value_counts()

    #keep active users 
    df = df[df['userId'].isin(user_counts[user_counts >= min_user_ratings].index)]

    return df 