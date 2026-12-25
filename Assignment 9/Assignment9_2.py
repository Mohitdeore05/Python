def ChkGreater(x,y):
    if(x>y):
        return True
    else:
        return False
    

def main():
    
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    iRet = ChkGreater(a,b)

    if(iRet == True):
        print(a,"is greater.")
    else:
        print(b,"is greater.")

if __name__ == "__main__":
    main()