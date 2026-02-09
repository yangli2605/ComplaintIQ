"""Complaint chatbot using RAG + LLM."""
import os
from pathlib import Path
from typing import Optional
from data_loader import ComplaintsDataLoader
from rag_store import VectorStore, RAGPipeline
from llm_manager import LlamaLLM, ModelFinder


class ComplaintChatbot:
    """RAG-based chatbot for complaint analysis and summarization."""
    
    def __init__(self, llm_model_path: Optional[str] = None, vector_store_path: str = "vector_store"):
        """
        Initialize the chatbot.
        
        Args:
            llm_model_path: Path to GGUF model file. If None, will search for largest model.
            vector_store_path: Path to save/load vector store
        """
        self.vector_store_path = vector_store_path
        self.llm = None
        self.rag = None
        self.vector_store = None
        
        # Initialize LLM
        self._init_llm(llm_model_path)
        
        # Load or create vector store
        self._init_vector_store()
    
    def _init_llm(self, model_path: Optional[str]) -> None:
        """Initialize the language model."""
        if model_path is None:
            # Use configured model path
            from config import LLM_MODEL_PATH, LLM_MODEL_DIR
            model_path = LLM_MODEL_PATH or LLM_MODEL_DIR
            
            if not model_path:
                raise FileNotFoundError("No model path configured in config.py")
        
        print(f"\nInitializing LLM from: {model_path}")
        self.llm = LlamaLLM(model_path)
    
    def _init_vector_store(self) -> None:
        """Initialize or load vector store."""
        vector_store_dir = Path(self.vector_store_path)
        
        # Check if vector store exists
        if vector_store_dir.exists() and (vector_store_dir / "index.faiss").exists():
            print(f"\nLoading existing vector store from {self.vector_store_path}...")
            self.vector_store = VectorStore()
            self.vector_store.load(self.vector_store_path)
        else:
            print(f"\nCreating new vector store...")
            self._create_vector_store()
        
        # Initialize RAG pipeline
        self.rag = RAGPipeline(self.vector_store, self.llm)
    
    def _create_vector_store(self) -> None:
        """Create vector store from complaints data."""
        # Load complaints data
        loader = ComplaintsDataLoader("data/raw/complaints.csv")
        complaints = loader.preprocess()
        
        # Create and populate vector store
        self.vector_store = VectorStore()
        self.vector_store.add_documents(complaints)
        
        # Save for future use
        self.vector_store.save(self.vector_store_path)
    
    def answer_question(self, question: str, num_context: int = 5, 
                       max_tokens: int = 500) -> str:
        """
        Answer a question about complaints.
        
        Args:
            question: User's question
            num_context: Number of complaints to use as context
            max_tokens: Maximum tokens for generation
            
        Returns:
            Generated answer
        """
        print(f"\n{'='*60}")
        print(f"Question: {question}")
        print(f"{'='*60}")
        
        # Retrieve relevant complaints
        print(f"\nRetrieving {num_context} relevant complaints...")
        retrieved = self.rag.retrieve(question, k=num_context)
        
        print(f"\nTop complaint context:")
        for i, doc in enumerate(retrieved[:2], 1):
            print(f"\n[{i}] {doc[:150]}...")
        
        # Generate answer
        print(f"\nGenerating response...")
        answer = self.rag.generate(question, k=num_context, max_tokens=max_tokens)
        
        return answer
    
    def interactive_chat(self) -> None:
        """Start interactive chat session."""
        print("\n" + "="*60)
        print("COMPLAINT ANALYSIS CHATBOT")
        print("="*60)
        print("Ask questions about customer complaints.")
        print("Type 'quit' or 'exit' to stop.\n")
        
        while True:
            try:
                question = input("You: ").strip()
                
                if question.lower() in ['quit', 'exit']:
                    print("\nGoodbye!")
                    break
                
                if not question:
                    continue
                
                answer = self.answer_question(question)
                print(f"\nChatbot: {answer}\n")
                
            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except Exception as e:
                print(f"Error: {str(e)}")
                print("Please try again.\n")


def main():
    """Main entry point."""
    import sys
    
    try:
        # Initialize chatbot
        chatbot = ComplaintChatbot()
        
        # Check if running with test queries or interactive mode
        if len(sys.argv) > 1:
            # Run with provided questions
            questions = sys.argv[1:]
            for question in questions:
                answer = chatbot.answer_question(question)
                print(f"\nBot: {answer}\n")
        else:
            # Interactive mode
            chatbot.interactive_chat()
    
    except Exception as e:
        print(f"Error: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
