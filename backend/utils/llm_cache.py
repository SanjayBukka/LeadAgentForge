import json
import os
import hashlib
from pathlib import Path
from typing import Optional, Any
import logging

logger = logging.getLogger(__name__)

class LLMCache:
    """
    A simple file-based cache for LLM responses to reduce API costs and latency.
    """
    def __init__(self, cache_dir: str = "./data/llm_cache"):
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)

    def _get_cache_key(self, prompt: str, model: str, **kwargs) -> str:
        """Generate a unique key for the cache based on prompt and parameters."""
        # Sort kwargs to ensure consistent hashing
        params = json.dumps(kwargs, sort_keys=True)
        combined = f"{model}:{prompt}:{params}"
        return hashlib.md5(combined.encode('utf-8')).hexdigest()

    def get(self, prompt: str, model: str, **kwargs) -> Optional[str]:
        """Retrieve a cached response if it exists."""
        key = self._get_cache_key(prompt, model, **kwargs)
        cache_file = self.cache_dir / f"{key}.json"
        
        if cache_file.exists():
            try:
                with open(cache_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    logger.info(f"Cache hit for key: {key}")
                    return data.get('response')
            except Exception as e:
                logger.error(f"Error reading cache file: {e}")
        
        return None

    def set(self, prompt: str, model: str, response: str, **kwargs):
        """Store a response in the cache."""
        key = self._get_cache_key(prompt, model, **kwargs)
        cache_file = self.cache_dir / f"{key}.json"
        
        try:
            with open(cache_file, 'w', encoding='utf-8') as f:
                json.dump({
                    'prompt': prompt,
                    'model': model,
                    'params': kwargs,
                    'response': response,
                    'timestamp': os.path.getmtime(cache_file) if cache_file.exists() else None
                }, f, indent=2)
            logger.info(f"Cached response for key: {key}")
        except Exception as e:
            logger.error(f"Error writing cache file: {e}")

# Global cache instance
llm_cache = LLMCache()
