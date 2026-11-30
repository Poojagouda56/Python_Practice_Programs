"""
Question 8: Check whether a number is a Perfect Number
using a user-defined function.
"""

def chech_for_prefect_no(n):
    divisor_sum = 1 if n > 1 else 0

    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            divisor_sum += i
            pair = n // i

            if pair != i and pair != n:
                divisor_sum += pair

    if n > 1 and divisor_sum == n:
        print("It's a perfect number")
    else:
        print("It's not a perfect number")

n = int(input("Enter a number: "))
chech_for_prefect_no(n)