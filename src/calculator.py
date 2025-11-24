"""
Sample Calculator Module
Demonstrates basic Python functionality for testing workflows
"""

class Calculator:
    """A simple calculator class for demonstration purposes."""
    
    def add(self, a, b):
        """Add two numbers."""
        return a + b
    
    def subtract(self, a, b):
        """Subtract b from a."""
        return a - b
    
    def multiply(self, a, b):
        """Multiply two numbers."""
        return a * b
    
    def divide(self, a, b):
        """Divide a by b with improved error handling."""
        if b == 0:
            raise ValueError("Error: Division by zero is not allowed. Please provide a non-zero divisor.")
        return a / b

def main():
    """Main function to demonstrate calculator usage."""
    calc = Calculator()
    
    print("Calculator Demo")
    print(f"5 + 3 = {calc.add(5, 3)}")
    print(f"10 - 4 = {calc.subtract(10, 4)}")
    print(f"6 * 7 = {calc.multiply(6, 7)}")
    print(f"15 / 3 = {calc.divide(15, 3)}")

if __name__ == "__main__":
    main()
