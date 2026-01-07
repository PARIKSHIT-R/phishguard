import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, confusion_matrix

df = pd.read_csv("data/indian_scams_raw.csv")

X = df["text"]
y = df["label"]

vectorizer = TfidfVectorizer(stop_words="english")


X_vec = vectorizer.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_vec, y, test_size=0.3, random_state=42
)

model = MultinomialNB()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))
import pickle
import os

os.makedirs("model", exist_ok=True)

with open("model/phish_model.pkl", "wb") as f:
    pickle.dump((model, vectorizer), f)

print("\nModel saved to model/phish_model.pkl")

