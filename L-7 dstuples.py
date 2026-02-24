tuple1=("chemistry","maths","physics","english","ip")
print(tuple1)

print(tuple1[2])

name,age,gender,phoneno,address=("mahek",17,"f",9824377737,"surat")
print(name)
print(phoneno)
print(address)

for i in tuple1:
    print(i)
    
subjectlist=list(tuple1)
print(subjectlist)
subjectlist.append("biology")
print(subjectlist)

tuple1=tuple(subjectlist)
print(tuple1)