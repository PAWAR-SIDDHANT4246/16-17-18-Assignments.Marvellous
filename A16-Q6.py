def ChkNum(No):

    if(No>0):

        print("positive Number")

    elif(No<0):

        print("Negative Number")

    else:
        
        print("Zero")


def main():
    No1=int(input("Enter the number:"))

    ChkNum(No1)

if __name__=="__main__":
    main()