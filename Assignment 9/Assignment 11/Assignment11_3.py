def SumDigits(No):
    Sum = 0
    while No > 0:
        Digit = No % 10 
        Sum = Sum + Digit
        No = No // 10 

    return Sum

def main():
    a = int(input("Enter a number : "))

    iRet = SumDigits(a)
    print("Sum of digits is : ",iRet)

if __name__ == "__main__":
    main()