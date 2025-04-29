# Semantic Cache (Redis)

> Embedding-keyed cache wrapper — Redis-backed in production, dict-backed in tests.

Wraps every LLM call with a hash-keyed cache. In production this would use Redis with embedding-similarity lookup; here we use an in-process dict for zero-dependency demo purposes. Repeat queries return instantly from cache.

This is a **learning exercise / pattern demo, not a production system.** The default
`MockLLM` returns deterministic canned responses so the agent loop is fully runnable
without any API keys.

## Quickstart

```bash
pip install -r requirements.txt
python -m src.main
```

## Sample Output

```
Computed answer.
```

## Architecture

Hash the input, look up cache, call LLM on miss, store result.


```
input -> hash key -> cache hit? -> return cached | LLM -> store -> return
```


## Notes

- Uses a deterministic `MockLLM` by default. To swap in a real provider:
  ```python
  from src.mock_llm import MockLLM
  llm = MockLLM.with_real_llm(provider="openai")  # requires OPENAI_API_KEY env var
  ```
- License: MIT.
- Inspired by patterns from the agentic-AI ecosystem; original implementation.
