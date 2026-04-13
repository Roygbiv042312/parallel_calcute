import streamlit as st
import requests
import os

class Calculator:
    def __init__(self):
        self.result = 0
    
    def add(self, a, b):
        self.result = a + b
        return self.result
    
    def subtract(self, a, b):
        self.result = a - b
        return self.result
    
    def multiply(self, a, b):
        self.result = a * b
        return self.result
    
    def divide(self, a, b):
        if b == 0:
            print("Error: Cannot divide by zero!")
            return None
        self.result = a / b
        return self.result


def main():
    calc = Calculator()
    
    while True:

        try:
            
            expression = input("Enter expression: ").strip()
            
            if expression:
                result = eval(expression)
                print(f"\nExpression: {expression}")
                print(f"Result: {result}")
                print("\n" + "=" * 50 + "\n")
            else:
                print("No expression entered.")
        
        except Exception as e:
            print(f"Error calculating: {e}")
        
        another = input("Do another calculation? (y/n): ").strip().lower()
        if another != 'y':
            break


if __name__ == "__main__":
    main()
