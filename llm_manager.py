"""Local LLM management - supports GGUF and PyTorch models."""
from pathlib import Path
from typing import Optional
import os


class LlamaLLM:
    """Wrapper for local Llama LLM supporting both GGUF and PyTorch models."""
    
    def __init__(self, model_path: str, n_gpu_layers: int = 10, n_ctx: int = 2048):
        """
        Initialize Llama LLM.
        
        Args:
            model_path: Path to the GGUF model file or PyTorch model directory
            n_gpu_layers: Number of layers to offload to GPU (ignored for PyTorch)
            n_ctx: Context window size
        """
        self.model_path = Path(model_path)
        
        # Check if model exists
        if not self.model_path.exists():
            raise FileNotFoundError(f"Model not found at {model_path}")
        
        # Detect model type
        if str(model_path).endswith('.gguf'):
            self._init_gguf(model_path, n_gpu_layers, n_ctx)
        else:
            self._init_pytorch(model_path)
    
    def _init_gguf(self, model_path: str, n_gpu_layers: int, n_ctx: int):
        """Initialize GGUF model using llama-cpp-python."""
        try:
            from llama_cpp import Llama
        except ImportError:
            raise ImportError("Please install llama-cpp-python: pip install llama-cpp-python")
        
        print(f"Loading GGUF model from {model_path}...")
        print(f"Using n_gpu_layers={n_gpu_layers}, n_ctx={n_ctx}")
        
        self.llm = Llama(
            model_path=str(model_path),
            n_gpu_layers=n_gpu_layers,
            n_ctx=n_ctx,
            verbose=False
        )
        self.model_type = "gguf"
        print("GGUF model loaded successfully!")
    
    def _init_pytorch(self, model_path: str):
        """Initialize PyTorch model using transformers."""
        try:
            from transformers import AutoModelForCausalLM, AutoTokenizer
            import torch
        except ImportError:
            raise ImportError("Please install transformers: pip install transformers")
        
        print(f"Loading PyTorch model from {model_path}...")
        
        # Detect device
        device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"Using device: {device}")
        
        self.tokenizer = AutoTokenizer.from_pretrained(model_path)
        self.model = AutoModelForCausalLM.from_pretrained(
            model_path,
            device_map=device,
            torch_dtype=torch.float16 if device == "cuda" else torch.float32,
            low_cpu_mem_usage=True
        )
        self.model.eval()
        self.model_type = "pytorch"
        print("PyTorch model loaded successfully!")
    
    def generate(self, prompt: str, max_tokens: int = 500, temperature: float = 0.7, 
                 top_p: float = 0.95) -> str:
        """
        Generate text using the model.
        
        Args:
            prompt: Input prompt
            max_tokens: Maximum tokens to generate
            temperature: Sampling temperature
            top_p: Top-p sampling parameter
            
        Returns:
            Generated text
        """
        if self.model_type == "gguf":
            response = self.llm(
                prompt,
                max_tokens=max_tokens,
                temperature=temperature,
                top_p=top_p,
                echo=False
            )
            return response["choices"][0]["text"].strip()
        else:  # pytorch
            import torch
            
            inputs = self.tokenizer(prompt, return_tensors="pt").to(self.model.device)
            
            with torch.no_grad():
                outputs = self.model.generate(
                    **inputs,
                    max_new_tokens=max_tokens,
                    temperature=temperature,
                    top_p=top_p,
                    do_sample=True,
                    pad_token_id=self.tokenizer.eos_token_id
                )
            
            generated_text = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
            # Remove prompt from output
            return generated_text[len(prompt):].strip()
    
    def chat(self, messages: list, max_tokens: int = 500) -> str:
        """
        Generate chat response (if supported by model).
        
        Args:
            messages: List of message dicts with 'role' and 'content'
            max_tokens: Maximum tokens to generate
            
        Returns:
            Generated response
        """
        # Format messages into a prompt
        prompt = ""
        for msg in messages:
            role = msg.get("role", "user")
            content = msg.get("content", "")
            prompt += f"{role.upper()}: {content}\n"
        
        prompt += "ASSISTANT:"
        
        return self.generate(prompt, max_tokens=max_tokens)
    
    def cleanup(self):
        """Clean up model resources."""
        if self.model_type == "pytorch":
            import torch
            del self.model
            del self.tokenizer
            torch.cuda.empty_cache()


class ModelFinder:
    """Find GGUF model files in a directory."""
    
    @staticmethod
    def find_models(directory: str) -> list:
        """Find all GGUF model files in directory."""
        path = Path(directory)
        models = []
        
        if not path.exists():
            return models
        
        # Search for GGUF files
        for gguf_file in path.rglob("*.gguf"):
            models.append(str(gguf_file))
        
        return sorted(models)
    
    @staticmethod
    def get_largest_model(directory: str) -> Optional[str]:
        """Get the largest GGUF model file (usually best quality)."""
        models = ModelFinder.find_models(directory)
        
        if not models:
            return None
        
        # Find largest file
        largest = max(models, key=lambda x: Path(x).stat().st_size)
        return largest


if __name__ == "__main__":
    # Test model finder
    model_dir = r"D:\AImodels\Llama-3.1-8B"
    
    print(f"Searching for models in {model_dir}...")
    models = ModelFinder.find_models(model_dir)
    
    if models:
        print(f"Found {len(models)} model(s):")
        for model in models:
            size_gb = Path(model).stat().st_size / (1024**3)
            print(f"  - {Path(model).name} ({size_gb:.2f} GB)")
        
        largest = ModelFinder.get_largest_model(model_dir)
        print(f"\nLargest model: {Path(largest).name}")
    else:
        print("No GGUF models found")
