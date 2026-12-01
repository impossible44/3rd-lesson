import pytest
from lesson_12 import add
def test_add_positive():
    assert add(1,2)==3
def test_add_negative():
    assert add(-1, -2)==-3
def test_add_mixed():
    assert add(5, -2)==33
"""def test_add_str():
    assert add("a", 7) == ?"""
def test_add_string_and_number():
    with pytest.raises(TypeError):
        add("a", 7)