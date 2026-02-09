"""Setup and initialization script for the complaint chatbot."""
import sys
import subprocess
from pathlib import Path
from llm_manager import ModelFinder


def check_python_version():
    """Check if Python version is 3.8 or higher."""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"Error: Python 3.8+ required. Current version: {version.major}.{version.minor}")
        return False
    print(f"✓ Python {version.major}.{version.minor} detected")
    return True


def check_data_file():
    """Check if complaints.csv exists."""
    csv_path = Path("data/raw/complaints.csv")
    if csv_path.exists():
        size_mb = csv_path.stat().st_size / (1024 * 1024)
        print(f"✓ Complaints CSV found ({size_mb:.1f} MB)")
        return True
    else:
        print(f"✗ Complaints CSV not found at {csv_path}")
        return False


def check_llm_model():
    """Check if Llama model exists."""
    model_dir = r"D:\AImodels\Llama-3.1-8B"
    models = ModelFinder.find_models(model_dir)
    
    if models:
        largest = ModelFinder.get_largest_model(model_dir)
        size_gb = Path(largest).stat().st_size / (1024**3)
        print(f"✓ Llama model found: {Path(largest).name} ({size_gb:.1f} GB)")
        return True
    else:
        print(f"✗ No GGUF models found in {model_dir}")
        print(f"  Please place a GGUF model in {model_dir}")
        return False


def install_dependencies():
    """Install required Python packages."""
    print("\nInstalling dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements.txt"])
        print("✓ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("✗ Failed to install dependencies")
        return False


def run_initial_setup():
    """Run initial setup and validation."""
    print("="*60)
    print("COMPLAINT CHATBOT - SETUP WIZARD")
    print("="*60)
    
    checks = [
        ("Python Version", check_python_version),
        ("Data File", check_data_file),
        ("LLM Model", check_llm_model),
    ]
    
    all_passed = True
    for name, check_func in checks:
        print(f"\nChecking {name}...")
        if not check_func():
            all_passed = False
    
    if not all_passed:
        print("\n" + "="*60)
        print("Please fix the above issues before continuing.")
        print("="*60)
        return False
    
    print("\n" + "="*60)
    print("Installing dependencies...")
    print("="*60)
    
    if not install_dependencies():
        return False
    
    print("\n" + "="*60)
    print("SETUP COMPLETE!")
    print("="*60)
    print("\nYou can now run the chatbot:")
    print("  Interactive mode:  python chatbot.py")
    print("  Query mode:        python chatbot.py 'Your question here'")
    print("\nFirst run will create vector store from complaints data.")
    print("This may take a few minutes...")
    print("="*60)
    
    return True


if __name__ == "__main__":
    success = run_initial_setup()
    sys.exit(0 if success else 1)
