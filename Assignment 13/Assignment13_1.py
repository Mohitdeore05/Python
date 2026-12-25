def RectArea(Len,Width):
    return Len * Width

def main():
    a = int(input("Enter length : "))
    b = int(input("Enter width : "))

    iRet = RectArea(a,b)
    print("Area of rectangle is : ",iRet)

if __name__ == "__main__":
    main()