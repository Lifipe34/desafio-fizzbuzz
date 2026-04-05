from src.fizzbuzz import fizzbuzz

def test_retorna_fizz_quando_numero_eh_3():
    assert fizzbuzz(3) == "Fizz"

def test_retorna_buzz_quando_numero_eh_5():
    assert fizzbuzz(5) == "Buzz"