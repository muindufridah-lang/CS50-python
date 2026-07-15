from um import count

def test_accuracy():
    assert count("Hello, um, I am um Stephen um....")==3

def test_case():
    assert count("Hello, UM, world")==1

def test_words():
    assert count("this is um yummy")==1

def test_zero():
    assert count("hello people")==0
