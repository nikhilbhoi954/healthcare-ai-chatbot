import os
import chromadb
from app.embeddings import get_embedding

client = chromadb.PersistentClient(path="./vector_store")

collection = client.get_or_create_collection(
    name="healthcare_docs"
)


def ingest_documents():

    # collection.delete(where={})
    

    data_folder = "data"

    doc_id = 0

    for file in os.listdir(data_folder):

        if file.endswith(".txt"):

            filepath = os.path.join(
                data_folder,
                file
            )

            with open(
                filepath,
                "r",
                encoding="utf-8"
            ) as f:

                text = f.read()

            collection.add(
                ids=[str(doc_id)],
                documents=[text],
                metadatas=[
                    {
                        "source": file
                    }
                ],
                embeddings=[
                    get_embedding(text)
                ]
            )

            doc_id += 1

    return {
        "status": "success"
    }


def retrieve_context(question):

    results = collection.query(
        query_embeddings=[
            get_embedding(question)
        ],
        n_results=2
    )

    return results