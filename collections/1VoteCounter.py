from collections import Counter
import random
from GenerateAList import generateList

votes = []
voterPool = ["A", "B", "C"]

def main():
    generateList(votes, voterPool, 15, 19)
    votesFreq = Counter(votes)
    print(votesFreq)
    print(votesFreq.most_common(3))
    #making late votes:
    generateList(votes, voterPool, 3,5)
    votesFreq = Counter(votes)
    print("Winner:", votesFreq.most_common(1)[0][0])

main()