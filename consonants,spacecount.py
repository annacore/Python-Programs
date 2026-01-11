n=input("Enter a sentence: ")
vowels=0
consonants=0
Spacebar=0
specialchar=0
total=0
for i in n:
    if i=='a' or i=='e' or i=='i' or i=='o' or i=='u' or i=='A' or i=='E' or i=='I' or i=='O' or i=='U':
        vowels=vowels+1
    elif i==' ':
     Spacebar=Spacebar+1
    elif i in '@#$%&!*.,?;0123456789':
       specialchar=specialchar+1
    else:
        consonants=consonants+1
total=len(n)
print("Vowels=",vowels)
print("Consonants=",consonants)
print("Spacebar=",Spacebar)
print("Specialchar=",specialchar)
print("Total=",total)