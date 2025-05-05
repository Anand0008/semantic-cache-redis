"""Entry point for semantic-cache-redis.

Run: ``python -m src.main``
"""
from __future__ import annotations

from src.agent import CachedAgent
from src.mock_llm import MockLLM


def main() -> None:
    llm = MockLLM(seed=67)
    agent = CachedAgent(llm=llm)
    print(agent.run('hello'))
    print(agent.run('hello'))  # second call hits cache


if __name__ == "__main__":
    main()
