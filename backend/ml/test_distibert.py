import pandas as pd

from pathlib import Path

from sklearn.model_selection import (
    train_test_split
)

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

from transformers import pipeline


DATASET_PATH = Path(
    "data/YoutubeCommentsDataSet.csv"
)


df = pd.read_csv(DATASET_PATH)

df = df.dropna()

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


classifier = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)


predictions = []

for text in X_test:

    result = classifier(
        str(text)[:512]
    )[0]

    label = result["label"]

    if label == "POSITIVE":
        predictions.append("positive")
    else:
        predictions.append("negative")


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

print("\n===== DISTILBERT BENCHMARK =====\n")

print(f"Accuracy : {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall   : {recall:.4f}")
print(f"F1 Score : {f1:.4f}")

print("\nClassification Report\n")

print(
    classification_report(
        y_test,
        predictions
    )
)

print("\nConfusion Matrix\n")

print(
    confusion_matrix(
        y_test,
        predictions
    )
)

print("\nDataset Distribution\n")

print(
    df["Sentiment"].value_counts()
)