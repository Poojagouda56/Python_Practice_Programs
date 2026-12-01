"""
Question 11: Check whether a given number is a palindrome number.
"""

n=int(input("Enter a number:"))
temp=n
if n < 0:
    print("The given number is not a palindrome")
else:
    rev_num=0
    while n!=0:
        rev_num=rev_num*10+n%10
        n=n//10
    if rev_num==temp:
        print("The given number is a palindrome")
    else:
        print("The given number is not a palindrome")