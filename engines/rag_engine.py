from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma


persist_directory = "chroma_db"


embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


def store_text(text):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_text(text)

    vectordb = Chroma.from_texts(
        chunks,
        embedding,
        persist_directory=persist_directory
    )

    vectordb.persist()


def retrieve_docs(query):

    vectordb = Chroma(
        persist_directory=persist_directory,
        embedding_function=embedding
    )

    docs = vectordb.similarity_search_with_score(query, k=3)

    threshold = 1.0

    result = ""

    for doc, score in docs:

        if score < threshold:
            result += doc.page_content + "\n\n"

    if result == "":
        return None

    return result