def Addition(Arr):
    Sum = 0

    for i in Arr:
        Sum = Sum + i

    return Sum

def main():
    Size = int(input("Enter number of elements : "))

    Data = []

    print("Enter elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    Result = Addition(Data)

    print("Addition is :", Result)

if __name__ == "__main__":
    main()
