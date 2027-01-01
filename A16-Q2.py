def chkNum(No):
    if(No % 2==0):
        print("even number")
    else:
        print("Odd Number")
def main():
    Value=int(input("Enter Number:"))
    chkNum(Value)
if __name__=="__main__":
    main()