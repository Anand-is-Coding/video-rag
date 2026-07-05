from pathlib import Path

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


class VideoVectorStore:

    def __init__(self):

        self.embedding_model = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

    def build(self, documents):

        vector_store = FAISS.from_documents(
            documents=documents,
            embedding=self.embedding_model
        )

        return vector_store

    def save(self, vector_store, folder="vector_db"):

        folder = Path(folder)
        folder.mkdir(exist_ok=True)

        vector_store.save_local(str(folder))

    def load(self, folder="vector_db"):

        return FAISS.load_local(
            folder_path=folder,
            embeddings=self.embedding_model,
            allow_dangerous_deserialization=True
        )
