def Addition(No1 , No2):
    Result = 0
    Result = No1 + No2
    return Result

def Substraction(No1 , No2):
    Result = 0
    Result = No1 - No2
    return Result

def main():
    value1 = int(input("ENter first number : "))
    value2 = int(input("ENter first number : "))

    result = Addition(value1,value2)
    print("Addition is : ",result)

    result = Substraction(value1,value2)
    print("Substraction is : ",result)

if __name__ == "__main__":
    main()

