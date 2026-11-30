"""
Question 9: Print all perfect numbers from 1 to 10000.
"""
for i in range(1,10000+1,1):
    divisor_sum = 1 if i > 1 else 0

    for j in range(2, int(i**0.5) + 1):
        if i % j == 0:
            divisor_sum += j
            pair = i // j

            if pair != j and pair != i:
                divisor_sum += pair

    if i > 1 and divisor_sum == i:
        print(i,end=" ")

'''or'''

for i in range(1, 10001):
    divisor_sum = 0

    for j in range(1, i):
        if i % j == 0:
            divisor_sum += j

    if divisor_sum == i:
        print(i, end=" ") 