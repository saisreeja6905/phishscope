import joblib

model = joblib.load("ml_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")


def predict_phishing_ml(email_text):
    vec = vectorizer.transform([email_text])

    prediction = model.predict(vec)[0]
    probability = model.predict_proba(vec)[0][1]

    return {
        "prediction": int(prediction),
        "probability": round(probability * 100, 2)
    }