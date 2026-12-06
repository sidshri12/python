#Reverse the order of words in a sentence.

def ReverseSentenceOrder(sentence):
    SentenceList = sentence.split(' ') #['hi', 'eh']
    SentenceLength = len(SentenceList)-1
    ReversedSentenceList = []
   
    for i in range(SentenceLength, -1, -1):
        ReversedSentenceList.append(SentenceList[i]) #the table adds the stuff

    print(" ".join(ReversedSentenceList))

    

def main():
    sentence = input("Enter a sentence: ")
    ReverseSentenceOrder(sentence)

main()
