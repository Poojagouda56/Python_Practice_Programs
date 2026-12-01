"""
Question 14: Check whether a given number is a prime number.
"""
n=int(input("Enter a number: "))
count=0
for i in range(1,n+1,1):
    if n%i==0:
        count+=1
if count==2:
    print("Its a Prime Number")
else:
    print("Its not a Prime Number")
    
'''or'''

n = int(input("Enter a number: "))
count = 0
for i in range(1, int(n**0.5) + 1):
    if n % i == 0:
        pair = n // i

        if pair == i:
            count += 1
        else:
            count += 2
            
if count==2:
    print("Its a Prime Number")
else:
    print("Its not a Prime Number")
