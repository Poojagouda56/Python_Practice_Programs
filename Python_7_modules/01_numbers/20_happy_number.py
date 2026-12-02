"""
Question 20: Check Happy Number.
"""

n = int(input("Enter a number: "))
temp = n
seen = set()

while temp != 1 and temp not in seen and temp > 0:
    seen.add(temp)
    total = 0

    while temp > 0:
        digit = temp % 10
        total += digit ** 2
        temp //= 10

    temp = total

if temp == 1:
    print("It's a Happy Number")
else:
    print("It's not a Happy Number")