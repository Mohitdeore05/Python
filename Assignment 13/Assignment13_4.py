def Binary(No):
    binary = 0
    place = 1

    while No > 0:
        digit = No % 2
        binary = binary + digit * place
        place = place * 10
        No = No // 2

    return binary


def main():
    a = int(input("Enter a number: "))
    iRet = Binary(a)
    print("Binary number: ", iRet)


if __name__ == "__main__":
    main()