from src.load_data import load_movies,load_rating
from src.preprocess import merge_dataset,filter_data,clean_titles
from src.model import create_user_movie_matrix , compute_similarity
from src.recommend import recommend_movies

movies = load_movies()
ratings = load_rating()

print("movies data :")
print(movies.head())

print("ratings data :")
print(ratings.head())


print("\ndataset information :")
print("\ntotal movies :",movies.shape[0])
print("total ratings :",ratings.shape[0])
print("unique users :", ratings['userId'].nunique())
print("Unique Movies Rated :",ratings['movieId'].nunique())

print("\n missing values in movies:")
print(movies.isnull().sum())

print("\nmissing values in ratings:")
print(ratings.isnull().sum())


df = merge_dataset(movies,ratings)
df = clean_titles(df)

print("\nmerged dataset :")
print(df.head())

print("\nColumns :")
print(df.columns)

df_filtered = filter_data(df)

print("\nAfter Filtering:\n")
print("Remaining Rows :",df_filtered.shape[0])
print("Remaining Users :",df_filtered['userId'].nunique())
print("Remaining movies :",df_filtered['title'].nunique())


user_movie_matrix = create_user_movie_matrix(df_filtered)
 
print("\nMatrix Shape :")
print(user_movie_matrix.shape)

print("\nMatrix Sample :")
print(user_movie_matrix.head())


similarity_matrix = compute_similarity(user_movie_matrix)

print("\nsimilarity Matrix shape :")
print(similarity_matrix.shape)



movie_name = input("\nEnter a movie name: ")

recommendations = recommend_movies(movie_name, user_movie_matrix, similarity_matrix)

print("\nRecommended Movies:")
for movie,score in recommendations:
    print(f"{movie} | similarity: {score}")
