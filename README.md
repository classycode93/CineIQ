# 🎬 CineIQ — Intelligent Movie Recommendation System

**CineIQ** is an AI-powered movie recommendation system that suggests movies based on **user preferences and rating patterns**.  
The system uses **Collaborative Filtering with the SVD algorithm** to generate personalized recommendations.

It also enriches recommendations with additional movie information such as **posters, predicted ratings, and OTT streaming availability** using the **TMDB API**.

---

## 🚀 Features

• 🎯 **Personalized Recommendations** — Predicts movies a user may like using Collaborative Filtering (SVD)

• 👤 **New User Mode** — Select and rate movies to receive personalized recommendations

• 👥 **Existing User Mode** — Enter your User ID to get recommendations based on previous ratings

• 🖼 **Movie Posters** — Automatically fetched using the TMDB API

• ⭐ **Predicted Ratings** — Shows estimated rating for recommended movies

• 📺 **OTT Platform Detection** — Displays where the movie is available to watch

• 🔎 **Watch Search Link** — Provides a Google link if platform information is unavailable

• ⚡ **Interactive UI** — Built using Streamlit for a clean and simple interface

---

## 🧠 Recommendation Algorithm

CineIQ uses **Collaborative Filtering** implemented through the **SVD (Singular Value Decomposition)** algorithm from the **Surprise Library**.

### Recommendation Workflow

1. Load movie dataset (`movies.csv`)
2. Load user ratings dataset (`ratings.csv`)
3. Train an **SVD recommendation model**
4. Predict ratings for unseen movies
5. Rank predictions by estimated rating
6. Display top recommended movies

---

## 📂 Dataset

### movies.csv

Contains movie metadata.

| Column | Description |
|------|-------------|
| movieId | Unique movie identifier |
| title | Movie title |
| genres | Movie genres |

---

### ratings.csv

Contains user rating history.

| Column | Description |
|------|-------------|
| userId | Unique user identifier |
| movieId | Movie ID |
| rating | User rating |
| timestamp | Time of rating |

---

## 🏗 Project Structure
CineIQ
│
├── app.py
├── train_model.py
├── model.pkl
├── movies.csv
├── ratings.csv
└── README.md

---

## 🛠 Technologies Used

• Python  
• Streamlit  
• Pandas  
• Surprise Library  
• SVD Algorithm  
• Requests Library  
• TMDB API  

---

## ⚙️ Installation

Clone the repository 
https://github.com/classycode93/cineiq.git

Navigate into the project directory
Install dependencies

---

## ▶️ Running the Application

Start the Streamlit app

The application will automatically open in your browser.

---

## 🎬 Example Recommendation Output

**Recommended Movie**

🎥 Interstellar  

⭐ Predicted Rating: **4.72**

🖼 Poster displayed in the interface

📺 Available on:
- Netflix
- Amazon Prime

If the movie platform is not found, a **Google search link** is provided.

---

## 🔑 API Used

This project integrates the **TMDB API** to fetch:

• Movie posters  
• Streaming platform availability  

Website:  
https://www.themoviedb.org/

---

## 📌 Future Improvements

• Hybrid Recommendation System (Content + Collaborative)  
• Movie trailer integration  
• User authentication system  
• Deploy the application online  
• Add search autocomplete

---

## 👨‍💻 Author

**PAVULURI BHARATH**

B.Tech — Computer Science  

Interested in **Machine Learning, Data Science, and Intelligent Systems**
