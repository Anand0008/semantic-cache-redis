"""Smoke tests for semantic-cache-redis."""
from src.agent import CachedAgent
from src.mock_llm import MockLLM


def _agent():
    return CachedAgent(llm=MockLLM(seed=42))


def test_first_call_misses():
    agent = _agent()
    _result = agent.run("x")
    assert 'cached' not in _result


def test_second_call_hits():
    agent = _agent()
    _result = agent.run("x")
    assert isinstance(agent.run('x'), str) and 'cached' in agent.run('x')


