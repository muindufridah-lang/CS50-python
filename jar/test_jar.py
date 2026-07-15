from jar import Jar
import pytest

def test_init():
    with pytest.raises(ValueError):
        jar=Jar(-4)
    jar=Jar()
    assert jar.capacity==12
    assert jar.size==0

def test_str():
    jar=Jar(5)
    jar.deposit(2)
    assert str(jar)=="🍪🍪"

def test_deposit():
    jar=Jar(10)
    jar.deposit(5)
    assert jar.size==5

def test_invalid_deposit():
    jar=Jar(5)
    with pytest.raises(ValueError):
       jar.deposit(8)

def test_withdraw():
    jar=Jar(10)
    jar.deposit(9)
    jar.withdraw(2)
    assert jar.size==7

def test_invalid_withdraw():
    jar=Jar(5)
    jar.deposit(3)
    with pytest.raises(ValueError):
        jar.withdraw(5)




