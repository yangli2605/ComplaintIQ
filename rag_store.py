"""Vector store and retrieval augmented generation (RAG) implementation."""
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
from pathlib import Path
from typing import List, Tuple
import pickle


class VectorStore:
    """FAISS-based vector store for complaint embeddings."""
    
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        """
        Initialize vector store with embedding model.
        
        Args:
            model_name: Name of sentence-transformer model to use
        """
        print(f"Loading embedding model: {model_name}...")
        self.embedding_model = SentenceTransformer(model_name)
        self.index = None
        self.documents = []
        self.embeddings = None
    
    def add_documents(self, documents: List[str]) -> None:
        """
        Add documents to the vector store.
        
        Args:
            documents: List of text documents (complaint narratives)
        """
        print(f"Encoding {len(documents)} documents...")
        embeddings = self.embedding_model.encode(
            documents, 
            show_progress_bar=True,
            batch_size=32
        )
        
        # Create FAISS index
        embedding_dim = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(embedding_dim)
        self.index.add(embeddings.astype(np.float32))
        
        self.documents = documents
        self.embeddings = embeddings
        print(f"Added {len(documents)} documents to vector store")
    
    def search(self, query: str, k: int = 5) -> List[Tuple[str, float]]:
        """
        Search for relevant documents.
        
        Args:
            query: Query text
            k: Number of results to return
            
        Returns:
            List of (document, distance) tuples
        """
        query_embedding = self.embedding_model.encode([query])
        distances, indices = self.index.search(query_embedding.astype(np.float32), k)
        
        results = []
        for idx, distance in zip(indices[0], distances[0]):
            results.append((self.documents[idx], float(distance)))
        
        return results
    
    def save(self, directory: str) -> None:
        """Save vector store to disk."""
        path = Path(directory)
        path.mkdir(parents=True, exist_ok=True)
        
        # Save FAISS index
        faiss.write_index(self.index, str(path / "index.faiss"))
        
        # Save documents and model name
        with open(path / "documents.pkl", "wb") as f:
            pickle.dump(self.documents, f)
        
        with open(path / "model_name.txt", "w") as f:
            f.write(self.embedding_model.get_sentence_embedding_dimension().__str__())
        
        print(f"Vector store saved to {directory}")
    
    def load(self, directory: str) -> None:
        """Load vector store from disk."""
        path = Path(directory)
        
        # Load FAISS index
        self.index = faiss.read_index(str(path / "index.faiss"))
        
        # Load documents
        with open(path / "documents.pkl", "rb") as f:
            self.documents = pickle.load(f)
        
        print(f"Vector store loaded from {directory}")


class RAGPipeline:
    """RAG pipeline combining retrieval and generation."""
    
    def __init__(self, vector_store: VectorStore, llm):
        """
        Initialize RAG pipeline.
        
        Args:
            vector_store: VectorStore instance
            llm: Language model instance
        """
        self.vector_store = vector_store
        self.llm = llm
    
    def retrieve(self, query: str, k: int = 5) -> List[str]:
        """Retrieve relevant documents."""
        results = self.vector_store.search(query, k=k)
        return [doc for doc, _ in results]
    
    def generate(self, query: str, k: int = 5, max_tokens: int = 500) -> str:
        """
        Generate answer using retrieved documents.
        
        Args:
            query: User query
            k: Number of documents to retrieve
            max_tokens: Maximum tokens for generation
            
        Returns:
            Generated answer
        """
        # Retrieve relevant documents
        retrieved_docs = self.retrieve(query, k=k)
        
        # Create prompt with context
        context = "\n\n".join(retrieved_docs[:3])  # Use top 3 docs
        
        prompt = f"""Based on the following customer complaints, answer the question.

COMPLAINTS:
{context}

QUESTION: {query}

ANSWER:"""
        
        # Generate response
        response = self.llm.generate(prompt, max_tokens=max_tokens)
        return response


if __name__ == "__main__":
    # Test vector store
    test_docs = [
        "I received a damaged product and the company refused to refund",
        "The billing amount was incorrect on my credit card statement",
        "Customer service was very unhelpful when I called"
    ]
    
    store = VectorStore()
    store.add_documents(test_docs)
    
    results = store.search("What issues with products did customers have?")
    print("\nSearch results:")
    for doc, distance in results:
        print(f"Distance: {distance:.4f}, Doc: {doc[:100]}...")
