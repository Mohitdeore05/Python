def CheckVowel(str):
    if(str == "a" or str == "e" or str == "i" or str == "o" or str == "u"):
        return True
    else:
        return False

def main():
    Str1 = input("Enter a letter : ")

    iRet = CheckVowel(Str1)

    if(iRet == True):
        print("Vowel")
    else:
        print("Consonent")

if __name__ == "__main__":
    main()