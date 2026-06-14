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


def build_comment_memory():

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

    index = VectorStoreIndex.from_documents(
        documents,
        storage_context=storage_context,
        embed_model=embed_model
    )

    return index


def retrieve_examples(
    index,
    sentiment: str,
    top_k: int = 3
):

    retriever = index.as_retriever(
        similarity_top_k=top_k
    )

    results = retriever.retrieve(
        sentiment
    )

    return [
        r.text
        for r in results
    ]


memory_index = build_comment_memory()
