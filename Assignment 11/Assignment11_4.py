#reverse

def ReverseDigits(No):
    Reverse = 0
    while No > 0:
        Digit = No % 10
        Reverse = Reverse * 10 + Digit
        No = No // 10 

    print(Reverse)


def main():
    a = int(input("Enter a number : "))
    ReverseDigits(a)

if __name__ == "__main__":
    main()