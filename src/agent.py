"""CachedAgent — Caches LLM responses by input hash; second call returns cached value."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class CachedAgent:
    llm: object  # MockLLM or real-LLM wrapper

    def run(self, user_input: str) -> str:
        if not hasattr(self, '_cache'):
            self._cache: dict[int, str] = {}
        key = hash(user_input.lower().strip()) % 10000
        if key in self._cache:
            return self._cache[key] + ' (cached)'
        ans = self.llm.respond(user_input)
        self._cache[key] = ans
        return ans
