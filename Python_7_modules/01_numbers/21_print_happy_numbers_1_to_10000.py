"""
Question 21: Print all Happy Numbers from 1 to 10000.
"""
for i in range(1,10000+1):
    temp=i
    seen = set()
    while temp != 1 and temp not in seen and temp > 0:
        seen.add(temp)
        total = 0

        while temp > 0:
            digit = temp % 10
            total += digit ** 2
            temp //= 10

        temp = total
    if temp == 1:
        print(i,end=" ")