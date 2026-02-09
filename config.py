"""Configuration file for the complaint chatbot."""
import os
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).parent.resolve()
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

# Data files
COMPLAINTS_CSV = RAW_DATA_DIR / "complaints.csv"

# Vector store settings
VECTOR_STORE_DIR = PROJECT_ROOT / "vector_store"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"  # Fast, lightweight model

# LLM settings
LLM_MODEL_DIR = r"D:\AImodels\Llama-3.1-8B"
# Path to PyTorch model (leave as None to auto-detect GGUF, or set to model directory)
LLM_MODEL_PATH = r"D:\AImodels\Llama-3.1-8B"

# Generation settings
DEFAULT_MAX_TOKENS = 500
DEFAULT_TEMPERATURE = 0.7
DEFAULT_TOP_P = 0.95
DEFAULT_CONTEXT_SIZE = 5  # Number of complaints to use as context

# GPU settings (adjust based on your hardware)
GPU_LAYERS = 20  # Number of layers to offload to GPU
N_CTX = 2048  # Context window size

# Create directories if they don't exist
DATA_DIR.mkdir(parents=True, exist_ok=True)
RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)
VECTOR_STORE_DIR.mkdir(parents=True, exist_ok=True)

# Print configuration
if __name__ == "__main__":
    print("Configuration:")
    print(f"  Project Root: {PROJECT_ROOT}")
    print(f"  Complaints CSV: {COMPLAINTS_CSV}")
    print(f"  Vector Store: {VECTOR_STORE_DIR}")
    print(f"  LLM Model Dir: {LLM_MODEL_DIR}")
    print(f"  Embedding Model: {EMBEDDING_MODEL}")
