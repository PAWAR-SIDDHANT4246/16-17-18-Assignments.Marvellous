def Display(No):
    for i in range(No):
        for j in range(No):
            print("*",end=" ")
        print


def main():
    No1=int(input("Enter number:"))
    Display(No1)
    
if __name__=="__main__":
    main()