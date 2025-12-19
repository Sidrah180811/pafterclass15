def dueamnt(totamnt,payed):
    if totamnt>payed:
        return(totamnt-payed)
    else:
        return(payed-totamnt)
    
totamnt= float(input("Enter the bill amount"))
payed= float(input("Enter the amount you paid"))
print("The due amount is: ",dueamnt(totamnt,payed))