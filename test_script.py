#!/usr/bin/env python3
"""
Test script for demonstration purposes
"""

def hello_world():
    """Print a hello message"""
    print("Hello from test-repo-claude!")
    print("This is a test repository in the organization.")

def add_numbers(a, b):
    """Add two numbers together"""
    return a + b

if __name__ == "__main__":
    hello_world()
    result = add_numbers(5, 3)
    print(f"5 + 3 = {result}")
