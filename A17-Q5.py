def ChkPrime(No):
    Count=0

    for i in range(1,No+1):
        if (No%i==0):
            Count=Count+1

        if(Count==2):
            return True
        else:
            return False
def main():
    Value = int(input("Enter Number:"))

    Result =ChkPrime(Value)

    if(Result == True):
        print("Int is prime Number")
    else:
        print("it is not Prime Number")

if __name__=="__main__":
    main()