import streamlit as st
import pandas as pd
from surprise import Dataset, Reader, SVD
import requests
import re
import urllib.parse

# ---------------- CONFIG ----------------
API_KEY = "820e096efd0a9fd21230e07077b45043"   # <-- your TMDB v3 key
COUNTRY_CODE = "IN"

# ---------------- LOAD DATA ----------------
ratings = pd.read_csv("ratings.csv")
movies = pd.read_csv("movies.csv")

st.title("🎬 Movie Recommendation System")

reader = Reader(rating_scale=(0.5, 5))

# Base model (for existing users)
data = pd.merge(ratings, movies, on="movieId")
dataset = Dataset.load_from_df(data[['userId','movieId','rating']], reader)
trainset = dataset.build_full_trainset()
base_model = SVD()
base_model.fit(trainset)

# ---------------- FUNCTIONS ----------------
def recommend(model, user_id, n=5):
    movie_ids = movies['movieId'].unique()
    preds = []
    for mid in movie_ids:
        pred = model.predict(user_id, mid)
        preds.append((mid, pred.est))
    preds.sort(key=lambda x: x[1], reverse=True)
    return preds[:n]

def clean_title(title):
    return re.sub(r"\(\d{4}\)", "", title).strip()

def google_watch_link(movie_title):
    query = f"watch {clean_title(movie_title)} online"
    return "https://www.google.com/search?q=" + urllib.parse.quote(query)

def get_movie_details(movie_name, country=COUNTRY_CODE):
    try:
        clean_name = clean_title(movie_name)

        search_url = f"https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={clean_name}"
        res = requests.get(search_url).json()

        if res.get("results"):
            movie_id = res["results"][0]["id"]

            # Poster
            poster_path = res["results"][0].get("poster_path")
            poster_url = f"https://image.tmdb.org/t/p/w500{poster_path}" if poster_path else None

            # Providers
            provider_url = f"https://api.themoviedb.org/3/movie/{movie_id}/watch/providers?api_key={API_KEY}"
            provider_data = requests.get(provider_url).json()

            platforms = []
            if country in provider_data.get("results", {}):
                providers_data = provider_data["results"][country]
                for key in ["flatrate", "rent", "buy"]:
                    if key in providers_data:
                        platforms += [p["provider_name"] for p in providers_data[key]]

                platforms = list(set(platforms))  # remove duplicates

            return poster_url, platforms
    except:
        pass

    return None, []

# ---------------- UI ----------------
user_type = st.radio("Are you a new user or existing user?", ("New User", "Existing User"))

# -------- EXISTING USER --------
if user_type == "Existing User":
    user_id = st.number_input("Enter your User ID", min_value=1, step=1)

    if st.button("Get Recommendations"):
        recs = recommend(base_model, user_id)
        st.subheader("🎯 Recommended Movies:")

        for mid, rating in recs:
            title = movies[movies['movieId']==mid]['title'].values[0]
            poster, platforms = get_movie_details(title)

            cols = st.columns([1,3])
            with cols[0]:
                if poster:
                    st.image(poster, use_container_width=True)
                else:
                    st.write("No poster")

            with cols[1]:
                st.write(f"⭐ **{title}**")
                st.write(f"Predicted Rating: {rating:.2f}")
                if platforms:
                    st.write("Available on:", ", ".join(platforms))
                else:
                    st.write("⚠️ Not listed on major streaming platforms")
                    link = google_watch_link(title)
                    st.markdown(f"[🔍 Search where to watch]({link})")

            st.write("---")

# -------- NEW USER --------
else:
    st.subheader("Step 1: Select 5 movies you like")

    movie_list = movies['title'].tolist()
    liked_movies = []
    for i in range(5):
        m = st.selectbox(f"Movie you like #{i+1}", movie_list, key=f"like_{i}")
        liked_movies.append(m)

    st.subheader("Step 2: Rate these movies")
    new_user_id = ratings['userId'].max() + 1
    user_ratings = []

    for m in liked_movies:
        mid = movies[movies['title']==m]['movieId'].values[0]
        r = st.slider(f"Rating for {m}", 0.5, 5.0, 4.0, 0.5, key=f"rate_like_{m}")
        user_ratings.append([new_user_id, mid, r])

    st.subheader("Step 3: Rate some other movies")
    extra_movies = movies.sample(5)

    for _, row in extra_movies.iterrows():
        r = st.slider(f"Rating for {row['title']}", 0.5, 5.0, 3.0, 0.5, key=f"extra_{row['movieId']}")
        user_ratings.append([new_user_id, row['movieId'], r])

    if st.button("Get Recommendations"):
        new_df = pd.DataFrame(user_ratings, columns=['userId','movieId','rating'])
        ratings_new = pd.concat([ratings, new_df], ignore_index=True)

        data_new = pd.merge(ratings_new, movies, on="movieId")
        dataset_new = Dataset.load_from_df(data_new[['userId','movieId','rating']], reader)
        trainset_new = dataset_new.build_full_trainset()

        model_new = SVD()
        model_new.fit(trainset_new)

        recs = recommend(model_new, new_user_id)
        st.subheader("🎯 Recommended Movies for You:")

        for mid, rating in recs:
            title = movies[movies['movieId']==mid]['title'].values[0]
            poster, platforms = get_movie_details(title)

            cols = st.columns([1,3])
            with cols[0]:
                if poster:
                    st.image(poster, use_container_width=True)
                else:
                    st.write("No poster")

            with cols[1]:
                st.write(f"⭐ **{title}**")
                st.write(f"Predicted Rating: {rating:.2f}")
                if platforms:
                    st.write("Available on:", ", ".join(platforms))
                else:
                    st.write("⚠️ Not listed on major streaming platforms")
                    link = google_watch_link(title)
                    st.markdown(f"[🔍 Search where to watch]({link})")

            st.write("---")
