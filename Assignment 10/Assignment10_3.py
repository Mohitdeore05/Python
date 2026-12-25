def Factorial(x):
    fact = 1
    for i in  range(1,x+1):
        fact = fact * i
    print(fact)

def main():
    a = int(input("Enter a number : "))

    Factorial(a)

if __name__ == "__main__":
    main()