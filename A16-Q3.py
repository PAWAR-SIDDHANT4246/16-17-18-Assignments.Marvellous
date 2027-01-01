def Add(No1,No2):
    
    Ans = No1 + No2

    return Ans

def main():

    No1=int(input("Enter First Number:"))

    No2=int(input("Enter Second Number"))

    Result=Add(No1,No2)

    print("Addition is:",Result)

if __name__=="__main__":
    main()