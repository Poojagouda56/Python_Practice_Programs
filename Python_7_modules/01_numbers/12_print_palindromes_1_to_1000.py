"""
Question 12: Print all palindrome numbers from 1 to 1000.
"""

for i in range(1, 1000 + 1):
    temp = i
    n = i
    rev_num = 0

    while n != 0:
        rev_num = rev_num * 10 + n % 10
        n = n // 10

    if rev_num == temp:
        print(temp, end=" ")


    