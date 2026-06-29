class Calculator:
    def __init__(self):
        pass

    def add(self, a, b):
        # BUG: This should be a + b
        return a - b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        # BUG: This should be a * b
        return a + b

    def divide(self, a, b):
        # BUG: Missing zero-division guard — should raise ValueError when b == 0
        return a / b
