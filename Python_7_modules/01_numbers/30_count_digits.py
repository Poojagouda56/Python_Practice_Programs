"""
Question 30: Count the number of digits in a given number.
"""
n = int(input("Enter the number: "))
count = 0
while n != 0:
    n = n // 10
    count += 1
print(f"The number of digits in the given number is: {count}")