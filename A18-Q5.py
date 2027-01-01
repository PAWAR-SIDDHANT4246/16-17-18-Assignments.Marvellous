import MarvellousNum

def ListPrime(Arr):
    Sum = 0

    for i in Arr:
        if (MarvellousNum.ChkPrime(i) == True):
            Sum = Sum + i

    return Sum

def main():
    Size = int(input("Enter number of elements : "))

    Data = []

    print("Enter elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    Result = ListPrime(Data)

    print("Addition of prime numbers is :", Result)

if __name__ == "__main__":
    main()
