"""
Question 7: Check whether a number is a Perfect Number
without using a function.
"""
n=int(input("enter a number"))
temp=n
sum=0
for i in range(1,n):
    if n%i==0:
        sum=sum+i
if temp==sum:
    print("It's a perfect number")
else:
    print("It's Not a perfect number")
    
'''or'''
    
n = int(input("Enter a number: "))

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