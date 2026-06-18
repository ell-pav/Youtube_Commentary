import joblib


model = joblib.load(
    "backend/ml/linear_svc_sentiment.pkl"
)

vectorizer = joblib.load(
    "backend/ml/vectorizer.pkl"
)


def analyze_sentiment(text: str):

    text_vec = vectorizer.transform(
        [text]
    )

    prediction = model.predict(
        text_vec
    )[0]

    return {
        "label": prediction
    }