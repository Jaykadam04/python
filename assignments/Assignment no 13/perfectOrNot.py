n = int(input("Input: "))

total = 0
for i in range(1, n // 2 + 1):
    if n % i == 0:
        total += i

if total == n:
    print("Output: Perfect Number")
else:
    print("Output: Not a Perfect Number")
