import pytest
from funcs import ten_to_two, polindrom, reverse, even_or_odd, days_until_newyear
from sorts import *
from random import *


def test_ten_to_two():
    assert ten_to_two(123) == 1111011

def test_polindrom():
    assert polindrom(123321) == True

@pytest.mark.parametrize('x, expected', [(2, 'even'), (3, 'odd')])
def test_even_or_odd(x, expected):
    assert even_or_odd(x) == expected

def test_reverse_word():
    assert reverse('word') == 'drow'

def test_days_until_newyear():
    assert days_until_newyear(2025,11,15) == 47


@pytest.fixture()
def a():
    a = []
    for i in range(30):
        a.append(randint(0, 100))
    return a

def test_selection_sort(a):
    print("selection sort")
    assert selection_sort(a) == sorted(a)

def test_bubble_sort(a):
    print("bubble sort")
    assert bubble_sort(a) == sorted(a)

def test_insertion_sort(a):
    print("insertion sort")
    assert insertion_sort(a) == sorted(a)
