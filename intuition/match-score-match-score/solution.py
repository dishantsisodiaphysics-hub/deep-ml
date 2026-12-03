def match(taste, movie):
    # taste: how much you like each genre [action, romance, horror, comedy]
    # movie: how much of each genre the movie has
    # return one number: how much you'll enjoy it
    prod = 0
    for j in range(len(taste)):
        prod = prod + taste[j]*movie[j]
    return prod
    pass
