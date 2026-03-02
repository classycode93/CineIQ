import pandas as pd
from surprise import Dataset, Reader, SVD
import joblib

print("Loading data...")

# Load only required columns (saves memory)
ratings = pd.read_csv("ratings.csv", usecols=["userId", "movieId", "rating"])
movies = pd.read_csv("movies.csv", usecols=["movieId", "title"])

print("Data loaded")

# Reader for Surprise
reader = Reader(rating_scale=(0.5, 5))

print("Preparing dataset for Surprise...")
data = Dataset.load_from_df(ratings[["userId", "movieId", "rating"]], reader)
trainset = data.build_full_trainset()

print("Training model (optimized settings)...")

# OPTIMIZED SVD (faster + smaller model)
model = SVD(
    n_factors=50,     # default is 100 (we reduce)
    n_epochs=10,      # default is 20 (we reduce)
    lr_all=0.005,
    reg_all=0.02
)

model.fit(trainset)

print("Training finished")

# Save model (compressed)
joblib.dump(model, "model.pkl", compress=3)

print("Model saved as model.pkl")
