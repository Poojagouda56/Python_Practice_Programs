"""
Question 16: Check whether a given number is an Armstrong number.
"""

n = int(input("Enter a number: "))
temp = n
count = 0
total = 0

# Count the number of digits
while temp > 0:
    count += 1
    temp = temp // 10

temp = n

# Calculate the sum of digits raised to the power of digit count
while temp > 0:
    digit = temp % 10
    total += digit ** count
    temp = temp // 10

if total == n and n >= 0:
    print("It's an Armstrong Number")
else:
    print("It's not an Armstrong Number")