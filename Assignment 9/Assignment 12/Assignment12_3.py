def Addition(No1,No2):
    return No1 + No2

def Subtraction(No1,No2):
    return No1 - No2

def Multiplication(No1,No2):
    return No1 * No2

def Division(No1,No2):
    return No1 / No2

def main():
    a = int(input("Enter first number :"))
    b = int(input("Second first number :"))

    iRet = Addition(a,b)
    print("Addition is : ",iRet)

    iRet = Subtraction(a,b)
    print("Subtraction is : ",iRet)

    iRet = Multiplication(a,b)
    print("Multiplication is : ",iRet)
    
    iRet = Division(a,b)
    print("Division is : ",iRet)

if __name__ == "__main__":
    main()