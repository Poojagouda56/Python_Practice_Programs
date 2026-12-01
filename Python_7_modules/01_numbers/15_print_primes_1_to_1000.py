"""
Question 15: Print all prime numbers from 1 to 1000.
"""
for i in range(1,1000+1):
    count=0
    for j in range(1,i+1,1):
        if i%j==0:
            count+=1
    if count==2:
        print(i,end=" ")
    

'''or'''

for n in range(1,1000+1):
    count = 0
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            pair = n // i

            if pair == i:
                count += 1
            else:
                count += 2
    if count==2:
        print(n,end=" ")
