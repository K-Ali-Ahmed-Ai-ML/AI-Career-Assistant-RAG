from langchain_community.document_loaders import TextLoader
from langchain_text_splitters  import CharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings


def create_vector_store():

    documents = []

    files = [
        "career_docs/data_scientist.txt",
        "career_docs/data_analyst.txt",
        "career_docs/ai_engineer.txt"
    ]

    for file in files:

        loader = TextLoader(file)

        documents.extend(loader.load())

    text_splitter = CharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    docs = text_splitter.split_documents(documents)

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_db = Chroma.from_documents(
        documents=docs,
        embedding=embeddings,
        persist_directory="chroma_db"
    )

    return vector_db