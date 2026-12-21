def Factorial(Num):
    Fact=1
    for i in range(1,Num+1):
        Fact*=i
    print(Fact)



def main():
    Num1=int(input("Enter the first Number : "))
    Factorial(Num1)

if __name__ == "__main__":
    main()