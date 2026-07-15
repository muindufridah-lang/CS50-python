from bank import value

def test_h():
    assert value("h")==20

def test_hello():
    assert value("hello")==0

def test_word():
    assert value("word")==100

def test_upper():
    assert value("HELLO")==0

def test_phrase():
    assert value("How are you doing?")==20
