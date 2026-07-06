#write a program which aceepts one character and cheeks whether it is Vowel or Consonant

def main():
    Chr = input("Enter a single character: ")
    Vowel = ["a", "e", "i", "o", "u"] 
    if Chr.lower() in Vowel:
        print("Entered character is Vowel..")
    else:
        print("Entered Charater is Consonant")
if __name__ == "__main__":
    main()