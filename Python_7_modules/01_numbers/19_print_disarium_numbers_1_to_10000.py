"""
Question 19: Print Disarium number from 1 to 10000.
"""

for n in range(1, 10000 + 1):
    temp = n
    count = 0
    total = 0

    # Count the number of digits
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

    if total == n:
        print(n, end=" ")