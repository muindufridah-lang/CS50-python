from working import convert
import pytest

def test_hours():
    assert convert("9 AM to 5 PM")=="09:00 to 17:00"

def test_minutes():
    assert convert("9:23 AM to 5:35 PM")=="09:23 to 17:35"
    assert convert("9:00 AM to 5 PM")=="09:00 to 17:00"

def test_to():
    with pytest.raises(ValueError):
        convert("6 AM 8 PM")
        
def test_inverse():
    assert convert("8 PM to 5 AM")=="20:00 to 05:00"

def test_Error():
    with pytest.raises(ValueError):
        convert("6 AM to 20 PM")

