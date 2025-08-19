import os

from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings
from langchain.vectorstores import FAISS
from langchain.chains.question_answering import load_qa_chain
from langchain_community.llms import Ollama 

print("Hello! I am your local document assistant with Ollama. Let's get started.")
print("Loading the necessary libraries...")

pdf_path = "resume.pdf" 
loader = PyPDFLoader(pdf_path)
documents = loader.load()
print(f"Loaded {len(documents)} documents from {pdf_path}.")


text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
texts = text_splitter.split_documents(documents)

embeddings = OllamaEmbeddings(model="nomic-embed-text")

vector_store = FAISS.from_documents(texts, embeddings)


llm = Ollama(model="llama3")

chain = load_qa_chain(llm, chain_type="stuff")
print("The system is ready for Q&A. You can start asking questions.")

while True:
    query = input("\nPlease enter your question (or type 'exit' to quit): ")
    
    if query.lower() == 'exit':
        print("Bye!")
        break

    docs = vector_store.similarity_search(query)
    
    result = chain.run(input_documents=docs, question=query)
    
    print(f"\nResponse: {result}")
