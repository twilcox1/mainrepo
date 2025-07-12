from twttr import shorten
import pytest

def test_uppercase():
    assert shorten("WHAT IS UP") == "WHT S P"

def test_lowercase():
    assert shorten("what is up") == "wht s p"

def test_int():
    with pytest.raises(ValueError):
        shorten(1)

