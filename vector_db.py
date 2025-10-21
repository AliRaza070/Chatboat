from langchain_huggingface import HuggingFaceEmbeddings
import chromadb
from langchain.document_loaders import DirectoryLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter



embedding=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")


# load data

loader = DirectoryLoader("data", glob="**/*.txt", loader_cls=TextLoader)
documents = loader.load()


# Split data

splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
docs = splitter.split_documents(documents)


# create and save db
vectordb = chromadb.from_documents(
    documents=docs,
    embedding=embedding,
    persist_directory="chroma_db"
)
vectordb.persist()

results = vectordb.similarity_search(user_query, k=3)
context = "\n".join([r.page_content for r in results])



prompt = f"""
    You are a helpful assistant for the company.
    Use the following company documents to answer the user's question accurately.

    ### Company Knowledge:
    {context}

    Answer clearly, using the provided company data only.
    """