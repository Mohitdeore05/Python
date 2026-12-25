#PRIME

def CheckPrime(x):
    if(x == 1):
        return True
    else:        
        for i in range(2,x):
            if(x % i == 0):
                return False
            else:
                return True

def main():
    No = int(input("Enter a number : "))

    iRet = CheckPrime(No)

    if(iRet == True):
        print(No,"is a prime number.")
    else:
        print(No,"is not a prime number.")

if __name__ == "__main__":
    main()