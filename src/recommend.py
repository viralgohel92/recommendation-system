import pandas as pd



def find_closest_title(user_input ,user_movie_matrix):
    user_input = user_input.lower()

    for title in user_movie_matrix.index:
        if user_input in title.lower():
            return title
    
    return None


def recommend_movies(movie_title , user_movie_matrix , similarity_matrix,n=5):


    matched_title = find_closest_title(movie_title,user_movie_matrix)

    #check if movie exist 
    if matched_title is None:
        return["Movie not found in database"]
    
    movie_title = matched_title

    # get index of movie 
    movie_index = user_movie_matrix.index.get_loc(movie_title)

    #similarity score of the movie with all other 
    similarity_score = list(enumerate(similarity_matrix[movie_index]))

    #sort by similarity (descending)
    similarity_score = sorted(similarity_score,key=lambda x:x[1],reverse=True)

     # skip the first (it is the movie itself)
    similarity_score = similarity_score[1:n+1]

    # get movie titles , i[0] is index from similarity score like (0:22 , 1:55) so i[0] is index and i[1] is similarity score 
    recommended_movies = []
    for i in similarity_score:
        movie_title = user_movie_matrix.index[i[0]]
        similarity_value = i[1]
        recommended_movies.append((movie_title,round(similarity_value,3)))
    return recommended_movies