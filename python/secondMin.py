# 
# Creates a dictionary containing the names and marks of 5 students.



# Prints all student names and marks using a for loop.



# Finds and prints the student who scored the highest marks.



# Calculates and prints the average marks.
# 
# def prime(num):
#     flag=0
#     if num<2:
#         print(not prime)
        
    
#     for i in range(2,num):
#         if num%i==0:
#             flag=1
#             break
    

#     if flag==0:
#         print(num)


# for i in range(2,20):
#        prime(i)

def square(num):
    for n in range(2,num):
        flag=0
        for i in range(2,n):
            if n%i==0:
                flag=1
                break

        if flag==0:
            yield n

for i in square(20):
    print(i)

