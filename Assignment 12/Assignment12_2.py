def PrintFactor(No):
    for i in range(1,No+1):
        if(No % i == 0):
            print(i)

def main():
    a = int(input("Enter a number : "))
    PrintFactor(a)

if __name__ == "__main__":
    main()