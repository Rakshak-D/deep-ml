import math
def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    sum=0
    for i,v in enumerate(a):
        temp=a[i]-b[i]
        sum=sum + temp ** 2
    return math.sqrt(sum)   
