import chromadb
import os

class VectorClient:
    def __init__(self):
        chroma_host = os.environ.get("CHROMA_HOST")
        if chroma_host:
            self.client = chromadb.HttpClient(host=chroma_host, port=8000)
        else:
            self.client = chromadb.PersistentClient(path="../chromadb")
        self.collection = self.client.get_or_create_collection("documents")

    def query(self, query_embeddings, n_results=3):
        return self.collection.query(
            query_embeddings=query_embeddings,
            n_results=n_results
        )

    def store_chunks(self, chunks):
        ids = []
        documents = []
        embeddings = []

        for chunk in chunks:
            ids.append(f"{chunk['document_id']}_{chunk['chunk_order']}")
            documents.append(chunk["text"])
            embeddings.append(chunk["embedding"])

        self.collection.add(
            ids=ids,
            documents=documents,
            embeddings=embeddings
        )

    def delete_file(self, document_id):
        self.collection.delete(
            where={"document_id": document_id}
        )