#-------------Methods-------------
# This method should return the largest of 3 integers
def largestOfThree(x, y, z):
    if x<y and y<z:
        return z
    elif x>y and y>z:
        return x
    elif x>y and z>x:
        return z
    elif z<y and y>x:
        return y
    elif x>z and x>y:
        return x
    else:
        return y
# This method should combine all the words in the list into a sentence with spaces between
def formSentence(wordList):
    c=len(wordList)
    wordString = ""
    for i in range(0,c):
        wordString = wordString + wordList[i] + " "
        #print(wordList[i], end=" ")
    return wordString
        


# This method should combine all the words in the list in reverse into a sentence with spaces between
def reverseSentence(wordList):
    wort=len(wordList)
    wordString= ""
    for i in range(0,wort):
        wort=wort-1
        wordString= wordString+wordList[wort]+ " "
    return wordString
        #print(wordList[wort], end=" ")

#--------------Code--------------
a = int(input("Enter a number: "))
b = int(input("Enter another number: "))
c = int(input("Enter another number: "))

ans = largestOfThree(a, b, c)
print("The largest of the three numbers is " + str(ans))
print()

words = ["This", "will", "become", "the", "coolest", "sentence", "yahoo"]
sentence = formSentence(words)
print(sentence)

print()
print("The same sentence backwards!")
sentence = reverseSentence(words)
print(sentence)