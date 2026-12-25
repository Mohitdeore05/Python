def CountDigits(No):
    Count = 0
    while No > 0:
        No = No // 10 
        Count = Count + 1
    return Count

def main():
    a = int(input("Enter a number : "))

    iRet = CountDigits(a)
    print("Number of digits are : ",iRet)

if __name__ == "__main__":
    main()