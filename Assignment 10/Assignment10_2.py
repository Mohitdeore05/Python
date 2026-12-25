def Summation(x):
    sum = 0
    for i in  range(1,x+1):
        sum = sum + i
    print(sum)

def main():
    a = int(input("Enter a number : "))

    Summation(a)

if __name__ == "__main__":
    main()