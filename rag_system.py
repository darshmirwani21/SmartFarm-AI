import os
import json
from typing import List, Dict, Any
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
import chromadb
from config import Config

class FarmRAGSystem:
    def __init__(self):
        self.config = Config()
        self.embeddings = HuggingFaceEmbeddings(
            model_name=self.config.EMBEDDING_MODEL
        )
        self.llm = ChatOpenAI(
            openai_api_key=self.config.OPENAI_API_KEY,
            model_name=self.config.LLM_MODEL,
            temperature=0.1
        )
        self.vectorstore = None
        self.qa_chain = None
        self._initialize_vectorstore()
    
    def _initialize_vectorstore(self):
        """Initialize the Chroma vector store"""
        try:
            # Try to load existing vectorstore
            self.vectorstore = Chroma(
                persist_directory=self.config.CHROMA_PERSIST_DIRECTORY,
                embedding_function=self.embeddings
            )
            print("Loaded existing vectorstore")
        except:
            # Create new vectorstore if none exists
            self.vectorstore = Chroma(
                persist_directory=self.config.CHROMA_PERSIST_DIRECTORY,
                embedding_function=self.embeddings
            )
            print("Created new vectorstore")
    
    def add_documents(self, documents: List[Document]):
        """Add documents to the vector store"""
        if not documents:
            return
        
        # Split documents into chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.config.CHUNK_SIZE,
            chunk_overlap=self.config.CHUNK_OVERLAP
        )
        chunks = text_splitter.split_documents(documents)
        
        # Add to vectorstore
        self.vectorstore.add_documents(chunks)
        self.vectorstore.persist()
        print(f"Added {len(chunks)} document chunks to vectorstore")
    
    def create_qa_chain(self):
        """Create the question-answering chain"""
        # Custom prompt template for agricultural queries
        prompt_template = """You are an expert agricultural assistant with access to a comprehensive knowledge base about farming, crops, livestock, weather, and agricultural best practices. 

Use the following pieces of context to answer the question. If you don't know the answer based on the context, say that you don't know, don't try to make up an answer.

Context: {context}

Question: {question}

Answer: Provide a detailed, practical answer that would be helpful for farmers. Include specific recommendations, timing, and any relevant warnings or considerations."""

        prompt = PromptTemplate(
            template=prompt_template,
            input_variables=["context", "question"]
        )
        
        # Create the retriever
        retriever = self.vectorstore.as_retriever(search_kwargs={"k": 5})
        
        # Create the chain using the newer pattern
        def format_docs(docs):
            return "\n\n".join(doc.page_content for doc in docs)
        
        self.qa_chain = (
            {"context": retriever | format_docs, "question": RunnablePassthrough()}
            | prompt
            | self.llm
            | StrOutputParser()
        )
    
    def query(self, question: str) -> Dict[str, Any]:
        """Query the RAG system"""
        if not self.qa_chain:
            self.create_qa_chain()
        
        try:
            # Get the answer
            answer = self.qa_chain.invoke(question)
            
            # Get source documents
            retriever = self.vectorstore.as_retriever(search_kwargs={"k": 5})
            source_docs = retriever.get_relevant_documents(question)
            
            return {
                "answer": answer,
                "source_documents": [
                    {
                        "content": doc.page_content,
                        "metadata": doc.metadata
                    }
                    for doc in source_docs
                ]
            }
        except Exception as e:
            return {
                "answer": f"Error processing query: {str(e)}",
                "source_documents": []
            }
    
    def get_similar_documents(self, query: str, k: int = 5) -> List[Dict]:
        """Get similar documents without generating an answer"""
        try:
            docs = self.vectorstore.similarity_search(query, k=k)
            return [
                {
                    "content": doc.page_content,
                    "metadata": doc.metadata
                }
                for doc in docs
            ]
        except Exception as e:
            print(f"Error retrieving similar documents: {str(e)}")
            return []
