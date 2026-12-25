def Grade(No):
    if(No >= 75):
        print("Distinction")
    elif(No >= 60):
        print("First Class")
    elif(No >= 50):
        print("Second Class")
    elif(No < 50):
        print("Fail")

def main():
    a = int(input("Enter a number : "))

    if(a<1 or a>100):
        print("Invalid Input")

    Grade(a)

if __name__ == "__main__":
    main()