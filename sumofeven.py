n=int(input("Enter n="))
s=0
even=2
i=1
while i<=n:
    s=s+even
    even=even+2
    i=i+1
print("Sum =",s)