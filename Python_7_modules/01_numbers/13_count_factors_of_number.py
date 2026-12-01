"""
Question 13: Count the number of factors of a given number.
"""

n=int(input("Enter a number: "))
count=0
for i in range(1,n+1,1):
    if n%i==0:
        count+=1
print(count)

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

print(count)