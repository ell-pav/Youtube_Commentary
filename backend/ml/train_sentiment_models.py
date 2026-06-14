import pandas as pd
import mlflow
import mlflow.sklearn
import joblib

from pathlib import Path

from sklearn.model_selection import (
    train_test_split
)

from sklearn.feature_extraction.text import (
    TfidfVectorizer
)

from sklearn.linear_model import (
    LogisticRegression
)

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)


DATASET_PATH = Path(
    "data/YoutubeCommentsDataSet.csv"
)


df = pd.read_csv(DATASET_PATH)

df = df.dropna()

# si ton dataset contient neutral
df = df[
    df["Sentiment"].isin(
        ["positive", "negative"]
    )
]

X = df["Comment"]

y = df["Sentiment"]


X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


vectorizer = TfidfVectorizer(
    max_features=5000
)

X_train_vec = vectorizer.fit_transform(
    X_train
)

X_test_vec = vectorizer.transform(
    X_test
)


model = LogisticRegression(
    max_iter=1000,
    class_weight="balanced"
)

with mlflow.start_run():

    model.fit(
        X_train_vec,
        y_train
    )

    predictions = model.predict(
        X_test_vec
    )

    accuracy = accuracy_score(
        y_test,
        predictions
    )

    precision = precision_score(
        y_test,
        predictions,
        pos_label="positive"
    )

    recall = recall_score(
        y_test,
        predictions,
        pos_label="positive"
    )

    f1 = f1_score(
        y_test,
        predictions,
        pos_label="positive"
    )

    mlflow.log_param(
        "model",
        "LogisticRegression"
    )

    mlflow.log_param(
        "max_features",
        5000
    )

    mlflow.log_metric(
        "accuracy",
        accuracy
    )

    mlflow.log_metric(
        "precision",
        precision
    )

    mlflow.log_metric(
        "recall",
        recall
    )

    mlflow.log_metric(
        "f1_score",
        f1
    )

    mlflow.sklearn.log_model(
        sk_model=model,
        name="sentiment_model"
    )

print(f"Accuracy : {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall   : {recall:.4f}")
print(f"F1 Score : {f1:.4f}")

print(
    classification_report(
        y_test,
        predictions
    )
)

cm = confusion_matrix(
    y_test,
    predictions
)
print(cm)

print(df["Sentiment"].value_counts())

joblib.dump(
    model,
    "backend/ml/logistic_sentiment.pkl"
)

joblib.dump(
    vectorizer,
    "backend/ml/vectorizer.pkl"
)

print("Model saved.")