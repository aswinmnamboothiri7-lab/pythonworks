for raw in range (1,4):
    for coloumn in range (1,5):
        if coloumn%2==0:
            print("#",end="\t")
        else:
            print("@",end="\t")
    print()