from bank import value

def test_h():
    assert value('h') == 20

def test_hello():
    assert value('hello') == 0

def test_caps():
    assert value('HELLO') == 0

def test_int():
    assert value(1) == 100

