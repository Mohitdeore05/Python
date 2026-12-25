def Multiples(x):
    for i in  range(1,11):
        print(x*i)

def main():
    a = int(input("Enter a number : "))

    Multiples(a)

if __name__ == "__main__":
    main()