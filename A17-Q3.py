def Factorial(No):
    Fact=1

    for i in range(1,No+1):
        Fact=Fact*i
    return Fact
def main():
    No1=int(input("Enter the number:"))
    Result=Factorial(No1)
    print("Factorial is:",Result)
if __name__=="__main__":
    main()