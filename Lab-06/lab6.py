import math

#  TASK 1: safe integer input (3 attempts) 
def get_number(msg):
    for attempt in range(3):
        try:
            n = int(input(msg))
            if n < 0:
                raise ValueError("negative numbers are not allowed")
            return n
        except ValueError as e:
            print(f"Error: invalid input ({e}). Attempts left: {2 - attempt}")
    raise Exception("Too many invalid attempts")

# TASK 2: safe math operations (12) 
def safe_calc(op, x, y):
    ops = {
        "add": lambda: x + y,
        "sub": lambda: x - y,
        "mul": lambda: x * y,
        "div": lambda: x / y,
        "floordiv": lambda: x // y,
        "mod": lambda: x % y,
        "pow": lambda: float(x) ** y,
        "sqrt": lambda: math.sqrt(x - y),        
        "gcd": lambda: math.gcd(x, y),
        "percent": lambda: (x / y) * 100,
    }
    try:
        result = ops[op]()
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
    except OverflowError:
        return "Error: Overflow, result too large"
    except ValueError:
        return "Error: Invalid operation (e.g. sqrt of negative / log of 0)"
    except TypeError:
        return "Error: Wrong data type"
    except KeyError:
        return "Error: Unknown operation"
    except Exception as e:
        return f"Unexpected error: {e}"
    else:
        if result == 0 and x != 0 and y != 0 and op in ("mul", "div", "pow"):
            return "Error: Underflow"
        return result
    finally:
        print("(operation finished)")

#  Calculator 
try:
    x = get_number("Enter x: ")
    y = get_number("Enter y: ")

    names = ["add", "sub", "mul", "div", "floordiv", "mod", "pow", "sqrt","gcd", "percent"]
    print("Operations:", *names, "all")
    op = input("Choose operation (or 'all'): ").strip().lower()
    if op == "all":
        for name in names:
            print(name, "->", safe_calc(name, x, y))
    else:
        print("Result:", safe_calc(op, x, y))
except Exception as e:
    print("Program stopped safely:", e)
finally:
    print("Calculator closed.")