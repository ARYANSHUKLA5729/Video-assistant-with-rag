import os
from typing import List, Tuple
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain.prompts import PromptTemplate
from langchain_groq import ChatGroq
from langchain.schema.runnable import RunnablePassthrough


def build_rag_chain(transcript: str):
    """
    Build RAG chain from transcript for Q&A
    
    Args:
        transcript: Full transcript text
        
    Returns:
        RAG chain ready for queries
    """
    print("\n🧠 Building RAG chain...")
    
    try:
        # Split transcript into chunks
        print("  📂 Splitting transcript into chunks...")
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            separators=["\n\n", "\n", " ", ""]
        )
        chunks = text_splitter.split_text(transcript)
        print(f"  ✓ Created {len(chunks)} chunks")
        
        # Create embeddings
        print("  🔗 Creating embeddings...")
        embeddings = HuggingFaceEmbeddings(
            model_name="all-MiniLM-L6-v2",
            model_kwargs={"device": "cpu"}
        )
        print(f"  ✓ Embedding model loaded")
        
        # Create vector store
        print("  💾 Building vector store...")
        vectorstore = Chroma.from_texts(
            texts=chunks,
            embedding=embeddings,
            persist_directory="./chroma_db"
        )
        print(f"  ✓ Vector store created with {len(chunks)} documents")
        
        # Create retriever
        retriever = vectorstore.as_retriever(
            search_type="similarity",
            search_kwargs={"k": 3}
        )
        
        # Initialize Groq LLM
        llm = ChatGroq(
            model="mixtral-8x7b-32768",
            temperature=0.7,
            max_tokens=1000
        )
        
        # Create RAG chain
        print("  ⛓️ Creating RAG chain...")
        rag_chain = create_rag_chain(retriever, llm)
        print("  ✓ RAG chain ready")
        
        return rag_chain
    
    except Exception as e:
        print(f"  ❌ Failed to build RAG chain: {str(e)}")
        raise


def create_rag_chain(retriever, llm):
    """
    Create RAG chain using LangChain LCEL
    
    Args:
        retriever: Vector store retriever
        llm: Language model
        
    Returns:
        RAG chain
    """
    # Create prompt template
    prompt_template = """You are a helpful assistant answering questions about a meeting transcript.
Use the provided context to answer the question accurately. If the answer is not in the context, say "I don't have this information in the transcript."

Context:
{context}

Question: {question}

Answer:"""
    
    prompt = PromptTemplate(
        template=prompt_template,
        input_variables=["context", "question"]
    )
    
    # Create chain: retriever -> format context -> prompt -> llm
    def format_docs(docs):
        return "\n\n".join([doc.page_content for doc in docs])
    
    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
    )
    
    return chain


def ask_question(rag_chain, question: str) -> str:
    """
    Ask a question to the RAG chain
    
    Args:
        rag_chain: RAG chain from build_rag_chain
        question: User question
        
    Returns:
        Answer from RAG chain
    """
    try:
        # Invoke the chain
        result = rag_chain.invoke(question)
        
        # Extract text from response
        if hasattr(result, 'content'):
            answer = result.content
        else:
            answer = str(result)
        
        return answer.strip()
    
    except Exception as e:
        print(f"Error asking question: {str(e)}")
        return f"Sorry, I encountered an error: {str(e)}"


def cleanup_rag_db():
    """
    Clean up RAG database
    """
    import shutil
    
    if os.path.exists("./chroma_db"):
        try:
            shutil.rmtree("./chroma_db")
            print("✓ Cleaned up RAG database")
        except Exception as e:
            print(f"⚠️ Could not clean RAG database: {str(e)}")
