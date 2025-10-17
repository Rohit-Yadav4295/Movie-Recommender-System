import streamlit as st
import pickle
import pandas as pd
import requests
import joblib
import numpy as np

# =========================
# Load similarity matrix
# =========================
part1 = joblib.load('similarity_part1.pkl')
part2 = joblib.load('similarity_part2.pkl')
similarity = np.vstack([part1, part2])  # Combine 2 parts

# =========================
# Load movies
# =========================
movies_dict = pickle.load(open('movies_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)

# =========================
# Streamlit App Title
# =========================
st.title('🎬 Movie Recommender System')

# =========================
# Select movie dropdown
# =========================
selected_movie_name = st.selectbox(
    'Select a movie to get recommendations:',
    movies['title'].values
)

# =========================
# Function to fetch poster
# =========================
def fetch_poster(movie_id):
    try:
        response = requests.get(
            f'https://api.themoviedb.org/3/movie/{movie_id}?api_key=fb6d0dba9982df1cfa119aa30cc60d20&language=en-US'
        )
        data = response.json()
        poster_path = data.get('poster_path')
        if poster_path:
            return "https://image.tmdb.org/t/p/w500/" + poster_path
        else:
            return "https://via.placeholder.com/500x750?text=No+Image"
    except:
        return "https://via.placeholder.com/500x750?text=No+Image"

# =========================
# Recommendation function
# =========================
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    recommended_movies_posters = []
    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_movies_posters.append(fetch_poster(movie_id))
    return recommended_movies, recommended_movies_posters

# =========================
# Recommend button
# =========================
if st.button('Recommend'):
    names, posters = recommend(selected_movie_name)

    # Display in 5 columns
    cols = st.columns(5)
    for col, name, poster in zip(cols, names, posters):
        with col:
            st.text(name)
            st.image(poster)
