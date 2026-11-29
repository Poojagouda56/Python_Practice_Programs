"""
Question 5: Print odd numbers from 1 to 100 on one line
and even numbers from 1 to 100 on another line.
"""

print("Odd numbers:")
for i in range(1, 101, 2):
    print(i, end=" ")

print("\nEven numbers:")
for i in range(2, 101, 2):
    print(i, end=" ")

''' or '''

print("Odd numbers:")
for i in range(1, 101):
    if i % 2 != 0:
        print(i, end=" ")

print("\nEven numbers:")
for i in range(1, 101):
    if i % 2 == 0:
        print(i, end=" ")