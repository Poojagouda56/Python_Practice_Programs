"""
Question 25: Check whether a given number is a Krishnamurthy number.
"""

n=int(input("Enter the number:"))

temp=n
ans=0
while n!=0:
    r=n%10
    n=n//10
    factorial=1
    for i in range(1,r+1):
        factorial=factorial*i
    ans=ans+factorial

n=temp
if n==ans:
    print("The number is a Armstrong Number")
else:
    print("Not a Armstrong Number")    
    