for row in range(1,7):
    for coloumn in range(1,7):
        if row==1 or row==6 or coloumn==1 or coloumn==6 or coloumn==row or coloumn+row==7:

            print("*",end="\t")
        else:
            print(end="\t")
    print()