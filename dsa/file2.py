file=open("data.txt","r")
content=file.readlines()
countofline=len(content)
print("count of lines is",countofline)
for i in range(countofline):
    if(i==2) or (i==4):
        print(content[i])
file.close()