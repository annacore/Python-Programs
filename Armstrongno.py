n = int(input("Enter the number: "))
m = n
s = 0

while m != 0:
    r = m % 10
    s = s + r*r*r
    m = m // 10

if s == n:
    print(n, "is an Armstrong number")
else:
    print(n, "is not an Armstrong number")
