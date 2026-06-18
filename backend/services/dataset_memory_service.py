import pandas as pd

import faiss

from llama_index.core import (
    VectorStoreIndex,
    Document
)

from llama_index.vector_stores.faiss import (
    FaissVectorStore
)

from llama_index.embeddings.huggingface import (
    HuggingFaceEmbedding
)

from llama_index.core.storage.storage_context import (
    StorageContext
)
from pathlib import Path


embed_model = HuggingFaceEmbedding(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


def build_comment_memory(
        sentiment_filter: str
        ):

    BASE_DIR = Path(__file__).resolve().parent.parent.parent

    DATASET_PATH = (
    BASE_DIR
    / "data"
    / "YoutubeCommentsDataSet.csv"
)
    print(DATASET_PATH)
    df = pd.read_csv(
    DATASET_PATH
    )
    df = df.head(1000)
    df = df[
    df["Sentiment"].str.lower()
    ==
    sentiment_filter.lower()
]
    documents = []

    for _, row in df.iterrows():

        text = f"""
Sentiment: {row['Sentiment']}

Comment:
{row['Comment']}
"""

        documents.append(
            Document(text=text)
        )
    dimension = 384

    faiss_index = faiss.IndexFlatL2(
        dimension
    )

    vector_store = FaissVectorStore(
        faiss_index=faiss_index
    )

    storage_context = StorageContext.from_defaults(
        vector_store=vector_store
    )
    index = VectorStoreIndex.from_documents(
        documents,
        storage_context=storage_context,
        embed_model=embed_model
    )

    return index


def retrieve_examples(
    index,
    summary: str,
    top_k: int = 3
):

    retriever = index.as_retriever(
        similarity_top_k=top_k
    )

    results = retriever.retrieve(
    summary
    )

    return [
        r.text
        for r in results
    ]


positive_memory_index = build_comment_memory(
    "positive"
)

negative_memory_index = build_comment_memory(
    "negative"
)
