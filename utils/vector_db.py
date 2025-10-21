from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter



def embad_and_vector(user_query):

    embedding=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")


    # load data

    loader = DirectoryLoader("data", glob="**/*.txt", loader_cls=TextLoader)
    documents = loader.load()


    # Split data

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
    docs = splitter.split_documents(documents)


    # create and save db
    vectordb = Chroma.from_documents(
        documents=docs,
        embedding=embedding,
        persist_directory="chroma_db"
    )
   

    results = vectordb.similarity_search(user_query, k=3)
    context = "\n".join([r.page_content for r in results])
    return context