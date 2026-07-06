# Write a program which accepts one number and print s its factors


def factor(No):

    for i in range(1,No+1):
        if No % i == 0:
            print(i, end=" ")
        
def main():
    Value = int(input("Enter the number: "))
    print("the factors are: ", end="")
    factor(Value)

if __name__ == "__main__":
    main()
        
 