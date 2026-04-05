import pytest
from src.fizzbuzz import fizzbuzz

@pytest.mark.parametrize("entrada, esperado", [
    (3, "Fizz"),
    (6, "Fizz"),
    (5, "Buzz"),
    (10, "Buzz"),
    (15, "FizzBuzz"),
    (30, "FizzBuzz"),
    (1, "1"),
    (2, "2"),
    (4, "4")
])
def test_fizzbuzz_casos(entrada, esperado):
    assert fizzbuzz(entrada) == esperado