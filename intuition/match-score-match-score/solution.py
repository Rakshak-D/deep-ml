def match(taste, movie):
    # taste: how much you like each genre [action, romance, horror, comedy]
    # movie: how much of each genre the movie has
    # return one number: how much you'll enjoy it
    enjoy=0
    for index,value in enumerate(taste):
        temp=taste[index] * movie[index]
        enjoy=enjoy+temp

    return enjoy