def PrintEven(x):
    for i in  range(1,x+1):
        if(i%2 != 0):
            print(i)

def main():
    a = int(input("Enter a number : "))

    PrintEven(a)

if __name__ == "__main__":
    main()