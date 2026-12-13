from calculator import *
from batch_calculator import *

def test_add():
    assert add(2, 3) == 5

def test_divide():
    assert divide(6, 2) == 3

def test_divide_uneven():
    assert divide(5, 2) == 2.5

def test_subtract():
    assert subtract(5, 3) == 2

def test_multiply():
    assert multiply(4, 3) == 12

def test_multiply_by_0():
    assert multiply(64,0) == 0

def test_circleArea():
    assert circleArea(-4) == "Error"

def test_batch_add_valid():
    assert process_calculation(" add "," 4 ","8 ") == ("OK", 12, "")

def test_batch_invalid_operation():
    assert process_calculation("ad","","") == ("ERROR","","UNKNOWN_OPERATION")

def test_batch_invalid_number():
    assert process_calculation("add","five","six") == ("ERROR","","INVALID_NUMBER")

def test_batch_divide_by_0():
    assert process_calculation("divide","5","0") == ("ERROR","","DIVISION_BY_ZERO")
