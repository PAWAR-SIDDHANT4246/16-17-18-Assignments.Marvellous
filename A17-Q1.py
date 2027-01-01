import Arithmetic

def main():
    
    No1=int(input("Enter First number: "))

    No2=int(input("Enter Second Number: "))

    Ans = Arithmetic.Add(No1,No2)
    print("Addition is:",Ans)

    Ans = Arithmetic.Sub(No1,No2)
    print("Substraction is:",Ans)

    Ans = Arithmetic.Multi(No1,No2)
    print("Multiplication is:",Ans)

    Ans = Arithmetic.Div(No1,No2)
    print("Division is:",Ans)

  

if __name__=="__main__":
    main()