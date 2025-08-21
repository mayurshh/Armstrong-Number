n = int(input('Enter a number to verify it its Armstrong number or NOT: '))
no_of_digits = len(str(n))
total = 0
num = n
while num > 0:
    ld = num % 10
    total = total + (ld ** no_of_digits)
    num = num // 10 
    
if total == n:
        print(f"{n} is an Armstrong number.")
else:
        print(f"{n} is NOT an Armstrong number.")
