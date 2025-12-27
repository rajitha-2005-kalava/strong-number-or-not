def is_strong_number(n):
    import math
    temp = n
    sum_fact = 0

    while temp > 0:
        digit = temp % 10
        sum_fact += math.factorial(digit)
        temp //= 10

    return sum_fact == n


# Input from user
num = int(input("Enter a number: "))

if is_strong_number(num):
    print(num, "is a Strong number")
else:
    print(num, "is NOT a Strong number")

