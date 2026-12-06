import random
def generateList(list, pool, lower, upper, print=False):
    totalNumVotes = random.randint(lower,upper) #length of list
    
    for i in range(totalNumVotes):
        randomCandidate = pool[random.randint(0, len(pool)-1)]
        list.append(randomCandidate)
   
    if print == True:
        print(list)