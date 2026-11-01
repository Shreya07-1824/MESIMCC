def largest(*args):
    large=0
    for i in args:
        if i>large:
            large=i

    print(large)

largest(10,20,30,40)
