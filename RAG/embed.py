from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader , DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os
from langchain_ollama import OllamaEmbeddings


current_path = os.path.dirname(os.path.abspath(__file__))
embedding = OllamaEmbeddings(model= "nomic-embed-text:latest")
db_path = os.path.join(current_path ,"./db")
pdf_path = os.path.join(current_path , "./pdfs")

if os.path.exists(db_path) and os.listdir(db_path):
    vector = Chroma(
        embedding_function= embedding,
        persist_directory=db_path
    )

else :

    docs = DirectoryLoader(pdf_path , glob="**/*.pdf" , loader_cls=PyPDFLoader)

    loaded_docs = docs.load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=1000 ,  chunk_overlap=100)

    chunks = splitter.split_documents(loaded_docs)

    vector = Chroma.from_documents(
        embedding=embedding,
        documents=chunks,
        persist_directory=db_path
    )

retriever = vector.as_retriever( search_kwargs={ "k" : 3})