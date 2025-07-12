import pytest
from plates import is_valid

def test_numfirst():
    assert is_valid('1a4') == False

def test_letters():
    assert is_valid('apple') == True

def test_short():
    assert is_valid('a') == False

def test_long():
    assert is_valid('abcdefg') == False


