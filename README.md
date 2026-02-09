# Complaint Analysis Chatbot - RAG + LLM

A sophisticated chatbot for analyzing customer complaints using Retrieval-Augmented Generation (RAG) with a local Llama LLM.

## Features

- **RAG Pipeline**: Retrieves relevant complaints from the database and uses them as context
- **Local LLM**: Uses your local Llama 3.1 8B model for generating answers
- **Vector Store**: FAISS-based vector storage for fast similarity search
- **Product Categorization**: Understands complaints by product category
- **Interactive Chat**: Real-time conversation interface

## Architecture

```
User Query
    ↓
Vector Search (FAISS) → Retrieve Top-K Relevant Complaints
    ↓
Context Aggregation
    ↓
Llama LLM with Context → Generate Answer
    ↓
Response to User
```

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Chatbot

**Interactive Mode:**
```bash
python chatbot.py
```

**Command Line Mode (with specific questions):**
```bash
python chatbot.py "What are customers mostly complaining about?" "What product has the most complaints?"
```

## Project Structure

```
ComplaintIQ/
├── data/
│   ├── raw/
│   │   └── complaints.csv
│   └── processed/
├── vector_store/          # Created automatically
│   ├── index.faiss
│   └── documents.pkl
├── data_loader.py         # Data loading and preprocessing
├── rag_store.py           # Vector store and RAG pipeline
├── llm_manager.py         # LLM management
├── chatbot.py             # Main chatbot interface
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Components

### data_loader.py
- `ComplaintsDataLoader`: Loads and preprocesses complaint data
- Handles CSV parsing and data validation
- Provides statistics on complaints

### rag_store.py
- `VectorStore`: FAISS-based vector storage
- Handles embedding and similarity search
- Saves/loads vector store to disk
- `RAGPipeline`: Orchestrates retrieval and generation

### llm_manager.py
- `LlamaLLM`: Wrapper for local Llama model
- Text and chat generation
- `ModelFinder`: Automatically locates GGUF model files

### chatbot.py
- `ComplaintChatbot`: Main chatbot class
- Initializes LLM and vector store
- Provides interactive and programmatic interfaces

## Example Usage

### Python API

```python
from chatbot import ComplaintChatbot

# Initialize chatbot
bot = ComplaintChatbot()

# Ask a question
answer = bot.answer_question(
    "What are customers mostly complaining about?",
    num_context=5,
    max_tokens=500
)

print(answer)
```

### Interactive Mode

```bash
$ python chatbot.py

============================================================
COMPLAINT ANALYSIS CHATBOT
============================================================
Ask questions about customer complaints.
Type 'quit' or 'exit' to stop.

You: What are mostly customers complaining about?
[Vector retrieval and response generation...]
Bot: Based on the complaints analyzed, customers are primarily complaining about...
```

## Configuration

Edit `config.py` to customize:
- LLM model path and GPU settings
- Embedding model
- Generation parameters
- Vector store location

## Performance Tips

1. **GPU Acceleration**: Increase `GPU_LAYERS` in config.py (requires CUDA)
2. **Context Window**: Adjust `N_CTX` based on your RAM
3. **Batch Size**: Modify embedding batch size in rag_store.py
4. **Model Size**: Use appropriate GGUF quantization level:
   - Q4_K_M: Fast, moderate quality (recommended)
   - Q5_K_M: Better quality, slower
   - Q8_0: Highest quality, slowest

## Troubleshooting

### Model Not Found
- Ensure GGUF model file exists in `D:\AImodels\Llama-3.1-8B`
- Check file has `.gguf` extension
- Verify model is in GGUF format, not standard PyTorch

### Out of Memory
- Reduce `GPU_LAYERS` in config.py
- Decrease `N_CTX` context window
- Reduce `DEFAULT_CONTEXT_SIZE` for fewer complaints in context
- Use smaller quantization (Q3_K_M)

### Slow Generation
- Reduce `max_tokens` parameter
- Use GPU acceleration if available
- Reduce context size

## Advanced Features

### Custom Embeddings
Edit `rag_store.py` to use different embedding models:
```python
# Options: all-MiniLM-L6-v2 (fast), all-mpnet-base-v2 (accurate), etc.
store = VectorStore(model_name="all-mpnet-base-v2")
```

### Fine-tuning for Domain
Consider training custom embeddings on complaint text for better retrieval

### Batch Processing
Process multiple questions:
```python
questions = [
    "What product has most complaints?",
    "What are payment issues?",
    "How many complaints about shipping?"
]

for q in questions:
    answer = bot.answer_question(q)
    print(f"Q: {q}\nA: {answer}\n")
```

## System Requirements

- **Python**: 3.8+
- **RAM**: 8GB+ (recommended 16GB)
- **GPU**: Optional (NVIDIA with CUDA for acceleration)
- **Storage**: 10GB+ for model and vector store

## Model Info

**Llama 3.1 8B**
- Parameters: 8 billion
- Context: 8K tokens
- License: Community license
- Performance: Fast inference, good quality

## Citation

If you use this project, please cite:

- **Llama**: Meta AI
- **Sentence Transformers**: https://www.sbert.net/
- **FAISS**: https://github.com/facebookresearch/faiss
- **llama-cpp-python**: https://github.com/abetlen/llama-cpp-python

## License

This project is open source. See individual component licenses.
