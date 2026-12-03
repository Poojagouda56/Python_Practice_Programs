"""
Question 22: Find the HCF of two given numbers.
"""

a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
factors=[]
for i in range(1,min(a,b)+1):
    if a%i==0 and b%i==0:
        factors.append(i)
print(factors[-1])
        
        
'''or'''

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

while b != 0:
    remainder = a % b
    a = b
    b = remainder

print("HCF =", a)