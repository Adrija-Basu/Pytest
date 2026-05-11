def contain(word, char):
    if char in word:
        return True
    else:
        return False
    
def test_contain():
    assert contain("apple", "p")