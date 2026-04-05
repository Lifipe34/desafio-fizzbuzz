from src.fizzbuzz import fizzbuzz

def test_retorna_fizz_quando_numero_eh_3():
    assert fizzbuzz(3) == "Fizz"

def test_retorna_buzz_quando_numero_eh_5():
    assert fizzbuzz(5) == "Buzz"

def test_retorna_fizzbuzz_quando_numero_eh_15():
    assert fizzbuzz(15) == "FizzBuzz"

def test_retorna_proprio_numero_como_string():
    assert fizzbuzz(2) == "2"