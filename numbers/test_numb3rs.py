from numb3rs import validate
import pytest

def test_split():
    assert validate("45.3.2")==False
    assert validate("2.45.37.38.3")==False

def test_2digit():
    assert validate("45.36.6.89")==True

def test_3digit():
    assert validate("234.165.100.45")==True

def test_limits():
    assert validate("255.0.100.99")==True

def test_invalid():
    assert validate("345.35.46.37")==False
    assert validate("259.37.26.78")==False

def test_1stbyte():
    assert validate("15.546.267.367")==False

