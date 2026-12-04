"""
Question 29: Find the product of digits of a given number.
"""
n = int(input("Enter the number: "))
product = 1
while n != 0:
    r = n % 10
    n = n // 10
    product *= r
print(f"The product of digits of the given number is: {product}")