a=input("enter the string")
words=a.split(" ")
longest=""
for i in words:
    if(len(i)>len(longest)):
        longest=i
print(longest)