#Reverse a string without using slicing.


str = "Pratiksha"

rev = ""

for i in range(len(str)):
    rev = str[i] + rev

print(rev)