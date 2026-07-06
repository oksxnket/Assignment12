def Add(No1, No2):
    Addition = No1 + No2
    return Addition
    
def Sub(No1, No2):
    Substraction = No1 - No2
    return Substraction

def Mul(No1, No2):
    Multiplication = No1*No2
    return Multiplication

def Div(No1, No2):
    Division = No1/No2
    return Division

def main():
    Value1 = int(input("Enter the First Number: "))
    Value2 = int(input("Enter the Second Number: "))


    Ret = Add(Value1, Value2)
    print(f"The Addition is {Ret} ")

    Ret = Sub(Value1, Value2)
    print(f"The substraction is {Ret}")

    Ret = Mul(Value1, Value2)
    print(f"Multiplication is {Ret}")

    Ret = Div(Value1, Value2)
    print(f"Division is {Ret:.5f}")

if __name__ == "__main__":
    main()
