"""
Question 23: Find the LCM of two given numbers.
"""
a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
factors=[]
for i in range(1,min(a,b)+1):
    if a%i==0 and b%i==0:
        factors.append(i)
print("LCM = ",a*b//factors[-1])
        
        
'''or'''

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
num1=a
num2=b

while b != 0:
    remainder = a % b
    a = b
    b = remainder
hcf=a
print("LCM =", abs(num1*num2)//hcf)