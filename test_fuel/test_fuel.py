from fuel import convert
from fuel import gauge
import pytest

def test_convert():
    assert convert("3/4")==75

def test_round():
    assert convert("2/3")==67

def test_percentage():
    assert gauge(75)=="75%"

def test_empty():
    assert gauge(1)=="E"
    assert gauge(0)=="E"

def test_full():
    assert gauge(99)=="F"
    assert gauge(100)=="F"

def test_ValueError():
    with pytest.raises(ValueError):
         convert("10/3")
    with pytest.raises(ValueError):
        convert("three/four")
    with pytest.raises(ValueError):
        convert("-2/4")

def test_Zero_div():
    with pytest.raises(ZeroDivisionError):
        convert("100/0")




