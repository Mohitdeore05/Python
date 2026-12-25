#palindrome

def CheckPalindrome(No):
    Original = No
    Reverse = 0
    while No > 0:
        Digit = No % 10
        Reverse = Reverse * 10 + Digit
        No = No // 10 

    if(Original == Reverse):
        return True
    else:
        return False

def main():
    a = int(input("Enter a number : "))
    iRet = CheckPalindrome(a)

    if(iRet == True):
        print("Palindrome")
    else:
        print("Not Palindrome")

if __name__ == "__main__":
    main()