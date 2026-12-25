def CheckPerfect(No):
    sum = 0
    for i in range(1,No):
        if(No % i == 0):
            sum = sum + i

    if(sum == No):
        return True
    else:
        return False

def main():
    a = int(input("Enter a number : "))
    iRet = CheckPerfect(a)

    if(iRet == True):
        print("Perfect")
    else:
        print("Not Perfect")

if __name__ == "__main__":
    main()