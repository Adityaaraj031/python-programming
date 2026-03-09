#AmstrongNumber
a=int(input("enter the numbver = "))
for num in range(1, a):
    sum = 0
    temp = num

    while temp > 0:
        digit = temp % 10
        sum += digit**3
        temp //= 10

    if num == sum:
        print(num)