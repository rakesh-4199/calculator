class Calculator:
    def add(self, a, b):
        """Return a + b"""
        return a + b

    def subtract(self, a, b):
        """Return a - b"""
        return a - b

    def multiply(self, a, b):
        """Return a * b"""
        return a * b

    def divide(self, a, b):
        """Return a / b; raises ValueError on division by zero"""
        if b == 0:
            raise ValueError("Division by zero")
        return a / b

    def mod(self, a, b):
        """Return a % b"""
        if b == 0:
            raise ValueError("Modulo by zero")
        return a % b

    def power(self, a, b):
        """Return a ** b"""
        return a ** b

# convenience module-level API used by tests and cli
_calc = Calculator()

def add(a, b):
    return _calc.add(a, b)

def subtract(a, b):
    return _calc.subtract(a, b)

def multiply(a, b):
    return _calc.multiply(a, b)

def divide(a, b):
    return _calc.divide(a, b)

def mod(a, b):
    return _calc.mod(a, b)

def power(a, b):
    return _calc.power(a, b)