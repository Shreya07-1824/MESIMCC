def get_max(*num):
    if len(num)==0:
        return None
    max=num[0]
    for i in num:
        if i>max:
            max=i
    return max

print(get_max(2,3,4,5,6,7))
