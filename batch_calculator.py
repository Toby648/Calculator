"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide

def process_calculation(operation, a_text, b_text):
    """Return (status, result, error_code) for one calculation.

    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    See the brief for the full contract. You may add small helper functions.
    """
    allowed_operations = ["add","subtract","multiply","divide"]
    status = "OK"
    error_code = ""

    if operation.strip() in allowed_operations:
        if a_text == "" or b_text == "":
                status = "ERROR"
                result = ""
                error_code = "INVALID_NUMBER"
        else:
            try:
                a_num = float(a_text.strip())
                b_num = float(b_text.strip())
            except:
                status = "ERROR"
                result = ""
                error_code = "INVALID_NUMBER"
            else:
                if (float(a_text.strip()) > 1000 or float(a_text.strip()) < -1000) or \
                    (float(b_text.strip()) > 1000 or float(b_text.strip()) < -1000):
                    status = "ERROR"
                    result = ""
                    error_code = "INVALID_NUMBER"
                else:
                    if operation.strip() == "add":
                        result = add(a_num,b_num)
                    elif operation.strip() == "subtract":
                        result = subtract(a_num,b_num)
                    elif operation.strip() == "multiply":
                        result = multiply(a_num,b_num)
                    elif operation.strip() == "divide":
                        if b_num == 0:
                            status = "ERROR"
                            result = ""
                            error_code = "DIVISION_BY_ZERO"
                        else:
                            result = divide(a_num,b_num)
    else:
        status = "ERROR"
        result = ""
        error_code = "UNKNOWN_OPERATION"

    return(status, result, error_code)
