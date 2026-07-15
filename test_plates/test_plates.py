from plates import is_valid

def test_1st_letters():
    assert is_valid("D6")==False
    assert is_valid("65FTR")==False
    assert is_valid("6Y54")==False
    assert is_valid(".Y54")==False
    assert is_valid("6,54")==False

def test_length():
    assert is_valid("DF3423")==True
    assert is_valid("DH")==True

def test_lengthfalse():
    assert is_valid("6")==False
    assert is_valid("FRYHU7876")==False

def test_characters():
    assert is_valid("D F56")==False
    assert is_valid("DGF,65")==False

def test_zero():
    assert is_valid("DF057")==False
    assert is_valid("DF507")==True

def test_no_placement():
    assert is_valid("DFH6H8")==False
    assert is_valid("DF09FH")==False
    assert is_valid("DF096H")==False



