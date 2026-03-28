L=[2,1,3,5,4,6]
target=7
for ind1 in range(len(L)-1):
    for ind2 in range(ind1+1,len(L)):
        if L[ind1]+L[ind2]==target:
            print(f'the pairs of target values are-{L[ind1]} and {L[ind2]}  ')
