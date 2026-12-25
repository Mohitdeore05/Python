def PrintNumRev(No):
    
    for i in range(No,0,-1):
        print(i)
        i = i - 1

def main():
    a = int(input("Enter a number : "))
    PrintNumRev(a)

if __name__ == "__main__":
    main()