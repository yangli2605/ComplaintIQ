"""Test script for the complaint chatbot."""
import sys
from pathlib import Path


def test_imports():
    """Test if all required modules can be imported."""
    print("Testing imports...")
    try:
        import pandas
        import numpy
        import faiss
        import sentence_transformers
        print("✓ All imports successful")
        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False


def test_data_loader():
    """Test data loading."""
    print("\nTesting data loader...")
    try:
        from data_loader import ComplaintsDataLoader
        
        loader = ComplaintsDataLoader("data/raw/complaints.csv")
        df = loader.load_data()
        complaints = loader.preprocess()
        
        assert len(complaints) > 0, "No complaints loaded"
        assert all(isinstance(c, str) for c in complaints), "Invalid complaint format"
        
        print(f"✓ Data loader working ({len(complaints)} complaints)")
        return True
    except Exception as e:
        print(f"✗ Data loader error: {e}")
        return False


def test_vector_store():
    """Test vector store creation."""
    print("\nTesting vector store...")
    try:
        from rag_store import VectorStore
        
        test_docs = [
            "Customer received damaged product",
            "Billing error on credit card",
            "Poor customer service experience",
            "Late delivery of shipment",
            "Product quality is substandard"
        ]
        
        store = VectorStore()
        store.add_documents(test_docs)
        
        results = store.search("product problems", k=3)
        assert len(results) > 0, "No search results"
        
        print(f"✓ Vector store working (found {len(results)} results)")
        return True
    except Exception as e:
        print(f"✗ Vector store error: {e}")
        return False


def test_llm_availability():
    """Test if LLM model is available."""
    print("\nTesting LLM model availability...")
    try:
        from llm_manager import ModelFinder
        
        model_dir = r"D:\AImodels\Llama-3.1-8B"
        largest = ModelFinder.get_largest_model(model_dir)
        
        assert largest is not None, "No model found"
        
        size_gb = Path(largest).stat().st_size / (1024**3)
        print(f"✓ LLM model available ({Path(largest).name}, {size_gb:.1f} GB)")
        return True
    except Exception as e:
        print(f"✗ LLM model error: {e}")
        return False


def run_tests():
    """Run all tests."""
    print("="*60)
    print("COMPLAINT CHATBOT - TEST SUITE")
    print("="*60)
    
    tests = [
        test_imports,
        test_data_loader,
        test_vector_store,
        test_llm_availability,
    ]
    
    results = []
    for test_func in tests:
        try:
            results.append(test_func())
        except Exception as e:
            print(f"✗ Test failed with exception: {e}")
            results.append(False)
    
    print("\n" + "="*60)
    passed = sum(results)
    total = len(results)
    print(f"RESULTS: {passed}/{total} tests passed")
    print("="*60)
    
    if all(results):
        print("\n✓ All tests passed! Chatbot is ready to use.")
        print("\nRun: python chatbot.py")
        return True
    else:
        print("\n✗ Some tests failed. Please review the errors above.")
        return False


if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)
