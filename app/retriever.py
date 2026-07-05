from app.vector_store import VideoVectorStore


class VideoRetriever:

    def __init__(self):

        vector_store = VideoVectorStore()

        self.db = vector_store.load()

    def get_retriever(self):

        retriever = self.db.as_retriever(

            search_type="similarity",

            search_kwargs={
                "k": 5
            }

        )

        return retriever
