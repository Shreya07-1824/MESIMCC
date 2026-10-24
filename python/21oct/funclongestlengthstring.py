def get_max(*num):
    if len(num)==0:
        return None
    max=num[0]
    for i in num:
        if len(i)>len(max):
            max=i
    return max

print(get_max('shreya','sakshi','patil','suryawanshi'))