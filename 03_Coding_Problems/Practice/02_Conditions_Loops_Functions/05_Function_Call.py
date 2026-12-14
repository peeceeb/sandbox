"""
Question 4 — Practical coding
Write a closure named create_multiplier(factor).

Requirements:
1. It should contain an inner function named multiply(number).
2. The inner function should multiply number by factor.
3. Return the inner function.
4. Create double and triple using this closure.
"""


def create_multiplier(factor):

    def multiply(number):
        return factor*number

    return multiply

double=create_multiplier(2)
triple=create_multiplier(3)

print(double(10))  # 20
print(triple(10))  # 30
