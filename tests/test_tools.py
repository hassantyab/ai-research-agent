"""
Basic tests for the agent tools.
Run with: pytest tests/
"""
from agent.tools import python_repl


def test_python_repl_basic():
    result = python_repl.invoke({"code": "print(2 + 2)"})
    assert "4" in result


def test_python_repl_multiline():
    code = "for i in range(3):\n    print(i)"
    result = python_repl.invoke({"code": code})
    assert "0" in result and "1" in result and "2" in result


def test_python_repl_error_handling():
    result = python_repl.invoke({"code": "raise ValueError('oops')"})
    assert "Error" in result


def test_python_repl_no_output():
    result = python_repl.invoke({"code": "x = 1 + 1"})
    assert "no output" in result.lower()
