def ChkNum(No):
    if (No%5==0):
        return True
    else:
        return False

def main():
    No1=int(input("Enter the number :"))
    result = ChkNum(No1)
    print(result)
if __name__=="__main__":
    main()