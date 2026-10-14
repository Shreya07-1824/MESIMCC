file = open("data.txt" , "r")
content = file.readline()
words = content.split(" ")

print(words)

#1 print total no of words
count = len(words)
print(count)

#2 print all unique words
s = []

for i in words:
    if i not in s:
        s.append(i)
print("Unique Words : " ,s)

file.close()