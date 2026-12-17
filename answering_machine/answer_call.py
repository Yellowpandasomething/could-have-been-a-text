"""
answer_call.py
Yellowpandasomething (Cesar Welsh)
"""
# TODO: Add type annotations and a docstring for Exceeds


def answer_call(
        caller_code: str,
        same_area_code: bool,
        hour: int,
        minute: int) -> str | bool:
    """
    This function checks whether a given call is valid (real time), if the
    person being called doesn't want to be disturbed (10:00 PM to 7:00 AM),
    and if it should be answered (friends and relatives yes, telemarketers
    never, and unknown only if it is from the same area), then returns the
    decision (or error message).
    """
    # TODO: Add the 4 required parameters and write the code to pass all tests
    # 1st: Check hour
    if 0 <= hour <= 24:
        # 2nd: Check minute (and if day overflows)
        if 0 <= minute <= 59:
            if hour == 24 and minute > 0:
                return "Error: hours must be between 0 and 24."
            else:
                # 3rd: Check Quiet Time
                if 7 <= hour <= 22:
                    if hour == 22 and minute > 0:
                        return False
                    else:
                        # 4th: Check caller type
                        if caller_code.lower() == "f":
                            return True
                        elif caller_code.lower() == "r":
                            return True
                        elif caller_code.lower() == "t":
                            return False
                        # 5th: Check area code if unknown
                        elif caller_code.lower() == "u" and same_area_code:
                            return True
                        else:
                            return False
                else:
                    return False
        else:
            return "Error: minute must be between 0 and 59."
    else:
        return "Error: hours must be between 0 and 24."


if __name__ == "__main__":
    # TODO: Use code here to test your function (without running pytest)
    result = answer_call("F", True, 22, 1)
    print(result)
