def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:

    if len(a[0])!=len(b):
        return -1
    c=[]
    b_transpose=[list(row) for row in zip(*b)]

    for row in a:
        temp=[]
        for column in b_transpose:
            temp.append(sum([x*y for x,y in zip(row,column)]))
        c.append(temp)
            
    return c