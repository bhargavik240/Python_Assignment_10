def Print_Odd(Num):
    for i in range(1,Num+1):
        if(i%2!=0):
            print(i ,end=" ")
        

def main():
    Num1=int(input("Enter the first Number : "))
    Print_Odd(Num1)

if __name__ == "__main__":
    main()