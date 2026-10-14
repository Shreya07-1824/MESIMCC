file=open("data.txt","r")
content=file.read()
print(content)
count=0
vowel="AEIOUaeiou"
for i in content:
    if i in vowel:
        count+=1
print("vowel count is",count)
file.close()

