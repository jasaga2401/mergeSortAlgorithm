
def addingNum(n):

    #if (n == 1):

        #return 1

    return n + addingNum(n-1)


# main program
n = 5
print(addingNum(n))
