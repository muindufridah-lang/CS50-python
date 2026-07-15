import pytest
from twttr import shorten

def test_lowercase():
    assert shorten("fridah")=="frdh"

def test_uppercase():
    assert shorten("FRIDAH")=="FRDH"

def test_number():
    assert shorten("fridah345")=="frdh345"

def test_punctuation():
    assert shorten("hello,people")=="hll,ppl"


