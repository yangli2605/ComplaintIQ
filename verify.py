"""
Verification script - Check if everything is set up correctly
"""

import sys
from pathlib import Path


def verify_project_structure():
    """Verify all required files exist."""
    print("\n" + "="*70)
    print("VERIFYING PROJECT STRUCTURE")
    print("="*70)
    
    required_files = {
        "chatbot.py": "Main chatbot entry point",
        "data_loader.py": "Data loading module",
        "rag_store.py": "RAG and vector store module",
        "llm_manager.py": "LLM management module",
        "config.py": "Configuration file",
        "examples.py": "Advanced examples",
        "setup.py": "Setup wizard",
        "test_setup.py": "Setup verification",
        "requirements.txt": "Python dependencies",
        "README.md": "Full documentation",
        "QUICKSTART.md": "Quick start guide",
        "INSTALL.md": "Installation guide",
    }
    
    base_path = Path(__file__).parent
    all_exist = True
    
    for filename, description in required_files.items():
        filepath = base_path / filename
        status = "✓" if filepath.exists() else "✗"
        print(f"{status} {filename:<20} - {description}")
        if not filepath.exists():
            all_exist = False
    
    return all_exist


def verify_data_files():
    """Verify data files exist."""
    print("\n" + "="*70)
    print("VERIFYING DATA FILES")
    print("="*70)
    
    base_path = Path(__file__).parent
    csv_path = base_path / "data" / "raw" / "complaints.csv"
    
    if csv_path.exists():
        size_mb = csv_path.stat().st_size / (1024 * 1024)
        print(f"✓ complaints.csv found ({size_mb:.1f} MB)")
        
        # Try to read first line to verify format
        try:
            with open(csv_path, 'r', encoding='utf-8', errors='ignore') as f:
                header = f.readline().strip()
                print(f"  Header: {header[:80]}...")
            return True
        except Exception as e:
            print(f"✗ Error reading CSV: {e}")
            return False
    else:
        print(f"✗ complaints.csv not found at {csv_path}")
        return False


def verify_llm_model():
    """Verify Llama model exists."""
    print("\n" + "="*70)
    print("VERIFYING LLM MODEL")
    print("="*70)
    
    model_dir = Path(r"D:\AImodels\Llama-3.1-8B")
    
    if model_dir.exists():
        gguf_files = list(model_dir.glob("**/*.gguf"))
        if gguf_files:
            print(f"✓ Found {len(gguf_files)} GGUF model(s):")
            for gguf_file in sorted(gguf_files):
                size_gb = gguf_file.stat().st_size / (1024**3)
                print(f"  - {gguf_file.name} ({size_gb:.1f} GB)")
            return True
        else:
            print(f"✗ No GGUF files found in {model_dir}")
            return False
    else:
        print(f"✗ Model directory not found: {model_dir}")
        return False


def verify_dependencies():
    """Check if key dependencies can be imported."""
    print("\n" + "="*70)
    print("VERIFYING PYTHON DEPENDENCIES")
    print("="*70)
    
    dependencies = {
        "pandas": "Data processing",
        "numpy": "Numerical computing",
        "faiss": "Vector similarity search",
        "sentence_transformers": "Text embeddings",
        "llama_cpp": "Local LLM inference",
    }
    
    all_installed = True
    for module, description in dependencies.items():
        try:
            __import__(module)
            print(f"✓ {module:<25} - {description}")
        except ImportError:
            print(f"✗ {module:<25} - {description}")
            all_installed = False
    
    return all_installed


def verify_space():
    """Check if there's enough disk space."""
    print("\n" + "="*70)
    print("VERIFYING DISK SPACE")
    print("="*70)
    
    import shutil
    base_path = Path(__file__).parent.drive
    
    stat = shutil.disk_usage(base_path)
    free_gb = stat.free / (1024**3)
    
    print(f"Free disk space: {free_gb:.1f} GB")
    
    if free_gb > 10:
        print("✓ Sufficient space for vector store and models")
        return True
    else:
        print("⚠ Warning: Less than 10GB free space")
        return free_gb > 5


def main():
    """Run all verifications."""
    print("\n")
    print("╔" + "="*68 + "╗")
    print("║" + " "*68 + "║")
    print("║" + "  COMPLAINTIQ - VERIFICATION & SETUP CHECK".center(68) + "║")
    print("║" + " "*68 + "║")
    print("╚" + "="*68 + "╝")
    
    checks = [
        ("Project Structure", verify_project_structure),
        ("Data Files", verify_data_files),
        ("LLM Model", verify_llm_model),
        ("Dependencies", verify_dependencies),
        ("Disk Space", verify_space),
    ]
    
    results = []
    for name, check_func in checks:
        try:
            result = check_func()
            results.append((name, result))
        except Exception as e:
            print(f"\n✗ Error during {name} check: {e}")
            results.append((name, False))
    
    # Summary
    print("\n" + "="*70)
    print("VERIFICATION SUMMARY")
    print("="*70)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status:<8} - {name}")
    
    print("\n" + "="*70)
    
    if passed == total:
        print(f"✓ ALL CHECKS PASSED ({passed}/{total})")
        print("\nYour chatbot is ready to use!")
        print("\nNext steps:")
        print("  1. Install dependencies: pip install -r requirements.txt")
        print("  2. Run chatbot: python chatbot.py")
        print("  3. Ask questions about complaints!")
        print("\nFor more info, see: QUICKSTART.md")
        return 0
    else:
        print(f"⚠ SOME CHECKS FAILED ({passed}/{total})")
        print("\nPlease fix the issues above before running the chatbot.")
        print("See INSTALL.md for troubleshooting help.")
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
