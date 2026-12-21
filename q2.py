def Mult_table(Num):
    Sum=0
    for i in range(Num+1):
        Sum+=i
    print(Sum)



def main():
    Num1=int(input("Enter the first Number : "))
    Mult_table(Num1)

if __name__ == "__main__":
    main()