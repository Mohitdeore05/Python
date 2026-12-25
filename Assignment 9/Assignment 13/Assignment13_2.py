def RectArea(Radius):
    return 3.14 * Radius * Radius

def main():
    r = int(input("Enter radius : "))

    iRet = RectArea(r)
    print("Area of circle is : ",iRet)

if __name__ == "__main__":
    main()