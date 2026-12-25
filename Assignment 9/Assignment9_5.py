def CheckDivisible(x):
    if(x % 3 == 0):
        return True
    else:
        return False

def main():
    a = int(input("Enter a number : "))
    iRet = CheckDivisible(a)

    if(iRet == True):
        print(a,"is divisible by 3")
    else:
        print(a,"is NOT divisible by 3")

if __name__ == "__main__":
    main()    