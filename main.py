from dotenv import load_dotenv     # yeh implecitily os  la deta h
from fastapi import FastAPI
from pydantic import BaseModel,Field

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough,RunnableParallel



load_dotenv()

#Fastapi ka obj bnaya
app=FastAPI(
    title="simple RAG with FastAPI",
    description="basic pdf RAG pipeline exposed via rest api"
)

# Create class
class QueryRequest(BaseModel):
    question:str=Field(...,min_length=2,description="user query")    # ... means yeh field hona hi chaiye

class AnswerRespose(BaseModel):
    status:str
    result: str

# import pdf
PDF_path="data/sample.pdf"

# create Loader
loader=PyPDFLoader(PDF_path)
docs=loader.load()

#create Splitter
splitter=RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=50)
chunks=splitter.split_documents(docs)

# create Embeddings
embeddings=HuggingFaceEmbeddings(model="sentence-transformers/all-MiniLM-L6-v2")

#create Vector Storew
vectorstore=InMemoryVectorStore.from_documents(chunks,embedding=embeddings)

#create Retriver
retriever=vectorstore.as_retriever(search_kwargs={"k":2})

#create llm moddel
llm = ChatGoogleGenerativeAI(
    model = "gemini-3.5-flash-lite",
    temperature = 0
)

#create parser
parser = StrOutputParser()

# create Format
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

# create Prompts
prompt = ChatPromptTemplate.from_messages([
    ("system","generate responnse based on the given context only"),
    ("human","context:{context}\n\n,question:{question}")

])

# Creating chain
rag_chain = {
    "question": RunnablePassthrough(),
    "context": retriever|format_docs
}|prompt|llm|parser

# crete query
# query=input("input your query")

# create response
# response=rag_chain.invoke(query)
# print(response)

#end point resgiter
@app.post("/ask",response_model=AnswerRespose)    # res. model = schema btane llm ko
def ask_question(req:QueryRequest):
    answer=rag_chain.invoke(req.question)
    return AnswerRespose(status="success 200",result=answer)

    print("hello")