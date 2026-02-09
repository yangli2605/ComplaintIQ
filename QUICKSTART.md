# Quick Start Guide

## 30-Second Setup

### Step 1: Install Dependencies
```bash
cd D:\MLE\Project3\ComplaintIQ
pip install -r requirements.txt
```

### Step 2: Run Chatbot
```bash
python chatbot.py
```

### Step 3: Ask Questions
```
You: What are mostly customers complaining about?
Bot: [generates answer based on complaint data]
```

---

## What's Happening Behind the Scenes

```
Your Question
    ↓
[Vector Embedding] - Converts your question to a vector using a fast embedding model
    ↓
[FAISS Search] - Finds the most relevant complaints in the database
    ↓
[Context Creation] - Combines top 5 relevant complaints as context
    ↓
[Llama LLM] - Generates an accurate answer using your local model
    ↓
Response to You
```

---

## Project Files Overview

| File | Purpose |
|------|---------|
| `chatbot.py` | Main chatbot entry point |
| `data_loader.py` | Loads and processes complaints CSV |
| `rag_store.py` | Vector database and RAG logic |
| `llm_manager.py` | Manages local Llama model |
| `config.py` | Configuration settings |
| `examples.py` | Advanced usage examples |
| `setup.py` | Initial setup wizard |
| `test_setup.py` | Verify installation |

---

## Usage Modes

### Interactive Chat
```bash
python chatbot.py
```
Type questions and get immediate responses.

### Single Query
```bash
python chatbot.py "What are customers complaining about?"
```

### Multiple Queries
```bash
python chatbot.py "Query 1?" "Query 2?" "Query 3?"
```

### Python API
```python
from chatbot import ComplaintChatbot

bot = ComplaintChatbot()
answer = bot.answer_question("What products have issues?")
print(answer)
```

---

## Advanced Examples

```bash
# Run example 1: Basic questions
python examples.py 1

# Run example 2: Statistics and analysis
python examples.py 2

# Run example 3: Extract themes
python examples.py 3

# Run example 4: Generate report
python examples.py 4

# Run example 5: Compare products
python examples.py 5
```

---

## Performance Notes

**First Run**: Will take 5-15 minutes to:
1. Load 95MB complaints CSV
2. Generate embeddings for all complaints
3. Build FAISS index
4. Load Llama model into memory

**Subsequent Runs**: Much faster (5-30 seconds) - uses cached vector store

**Generation Speed**: Depends on your GPU
- With GPU (20 layers): ~30-60 tokens/sec
- Without GPU: ~5-10 tokens/sec

---

## System Requirements

- **Python**: 3.8+
- **RAM**: 16GB recommended (8GB minimum)
- **GPU**: Optional (NVIDIA with CUDA for speedup)
- **Storage**: 10GB+ (for model + vector store)

---

## Troubleshooting

### "Model not found" error
- Check that `D:\AImodels\Llama-3.1-8B\` contains `.gguf` files
- Ensure you have the right model format

### Out of memory
- Reduce `GPU_LAYERS` in `config.py` (try 10 instead of 20)
- Reduce `DEFAULT_CONTEXT_SIZE` (try 3 instead of 5)
- Reduce `DEFAULT_MAX_TOKENS` (try 300 instead of 500)

### Slow responses
- First run processes all complaints, takes time
- Check GPU is being used: GPU_LAYERS > 0
- Reduce max_tokens for faster generation

### Vector store issues
- Delete `vector_store/` folder to rebuild from scratch
- Ensure complaints.csv is in `data/raw/`

---

## Configuration

Edit `config.py` for advanced settings:

```python
# Use different embedding model
EMBEDDING_MODEL = "all-mpnet-base-v2"

# Adjust LLM settings
GPU_LAYERS = 30  # More GPU acceleration
N_CTX = 4096     # Larger context window

# Generation parameters
DEFAULT_MAX_TOKENS = 1000
DEFAULT_TEMPERATURE = 0.5  # More focused answers
```

---

## Next Steps

1. ✅ Run `python chatbot.py` to test it
2. 📊 Run `examples.py` to see advanced features
3. 🔧 Edit `config.py` to optimize for your hardware
4. 📈 Build custom queries for your specific needs
5. 🚀 Integrate with your application

---

## Key Features

✨ **RAG + LLM**: Combines retrieval and generation for accurate answers
🔍 **Fast Search**: FAISS vector database for millisecond retrieval
🦙 **Local LLM**: No API costs, complete privacy with Llama 3.1
📊 **Context-Aware**: Uses real complaint data in responses
🎯 **Flexible**: Works with any question format
⚡ **Efficient**: Cached vector store for fast startup

---

Enjoy your complaint analysis chatbot! 🚀
