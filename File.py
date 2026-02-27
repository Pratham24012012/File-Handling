#1) Read the full file
fo=open("f1.txt") #read mode
print (fo.read()) #reading complete file
fo.close()

#2) read first five characters only
fo=open("f1.txt") #read mode
print(fo.read(5))
print(fo.read(5))
fo.close()

#3) count vowels in the file
fo=open("f1.txt")
ch=fo.read(1)
c=0
while ch:#if ch is existing
    if ch in ['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']:
        c+=1
    ch=fo.read(1)
print("Total number of vowels : ",c)