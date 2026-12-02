"""
Question 18: Check whether a given number is a Disarium number.
"""

n = int(input("Enter a number: "))
temp = n
count = 0
total = 0

# Count digits
while temp > 0:
    count += 1
    temp //= 10

temp = n

# Calculate Disarium sum
while temp > 0:
    digit = temp % 10
    total += digit ** count
    count -= 1
    temp //= 10

if total == n and n >= 0:
    print("It's a Disarium Number")
else:
    print("It's not a Disarium Number")