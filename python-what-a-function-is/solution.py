def is_even(n: int) -> bool:
    """
    Return True if n is even, False otherwise.
    """

    if n%2 == 0:
        return True
    else:
        return False

def greet_formal(name: str, title: str) -> str:
    op = title + " " + name
    return "Good day, " + op + "."


def apply_twice(func, value):
    result = func(value)
    result = func(result)
    return result
