# PDF RAG Application using LangChain and FastAPI

## Project Overview

This project is a simple Retrieval-Augmented Generation (RAG) application that allows users to ask questions based on the content of a PDF document.

It uses LangChain for building the RAG pipeline, HuggingFace for generating embeddings, an InMemory Vector Store for storing document embeddings, and Google Gemini as the LLM for generating answers..

## Features

- Load PDF documents using PyPDFLoader.
- Split documents into smaller chunks.
- Generate embeddings using HuggingFace.
- Store embeddings in an InMemory Vector Store.
- Retrieve relevant documents using a Retriever.
- Generate context-based answers using Google Gemini.
- Build a RAG pipeline using LangChain LCEL.
- FastAPI integration for REST API support.

## Technologies Used

- Python 3.12
- FastAPI
- LangChain
- HuggingFace Embeddings
- Google Gemini
- Pydantic
- Uvicorn
- Python-dotenv

## Project Structure

```text
PDF_RAG/
│
├── data/
│   └── sample.pdf
│
├── main.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
```

### 2. Navigate to Project Directory

```bash
cd PDF_RAG
```

### 3. Create Virtual Environment

```bash
py -3.12 -m venv venv
```

### 4. Activate Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the root directory.

Add your Google Gemini API key:

```env
GOOGLE_API_KEY=your_google_api_key
```

### 7. Add PDF Document

Place your PDF document inside the `data` folder.

Example:

```text
data/sample.pdf
```

## How the RAG Pipeline Works

1. **Document Loading:** PyPDFLoader loads the PDF document.
2. **Text Splitting:** RecursiveCharacterTextSplitter divides the document into smaller chunks.
3. **Embedding Generation:** HuggingFaceEmbeddings converts text chunks into numerical vectors.
4. **Vector Storage:** InMemoryVectorStore stores the generated embeddings.
5. **Retrieval:** Retriever searches for the top 2 relevant document chunks.
6. **Document Formatting:** Retrieved documents are combined into a single context string.
7. **Prompt Template:** Context and user questions are passed to the prompt.
8. **LLM:** Google Gemini generates an answer based on the retrieved context.
9. **Output Parser:** StrOutputParser converts the response into a string.

## RAG Architecture

```text
       PDF Document
            |
            v
       PyPDFLoader
            |
            v
      Text Splitter
            |
            v
          Chunks
            |
            v
       HuggingFace
        Embeddings
            |
            v
      Vector Store
            |
            v
        Retriever
            |
            v
      Relevant Docs
            |
            v
       Format Docs
            |
            v
     Prompt Template
            |
            v
       Google Gemini
            |
            v
      Output Parser
            |
            v
       Final Answer
```

## Running the Project

Run the Python application:

```bash
python main.py
```

Enter your question when prompted.

Example:

```text
Enter your question: What is this PDF about?
```

The application retrieves relevant information from the PDF and generates an answer using Google Gemini.

## Environment Variables

The following environment variable is required:

| Variable | Description |
|---|---|
| GOOGLE_API_KEY | Google Gemini API key |

## Important Notes

- The application uses an InMemory Vector Store.
- Vector embeddings are stored temporarily in memory.
- Restarting the application requires rebuilding the vector store.
- The PDF document must be available at the configured path.
- A valid Google Gemini API key is required.

## Author

Saransh Dwivedi