"""
Question 10: Reverse a given number without using string methods.
"""
n=int(input("Enter a number:"))
temp=n
rev_num=0
while n!=0:
    rev_num=rev_num*10+(n%10)
    n=n//10
print(rev_num)
