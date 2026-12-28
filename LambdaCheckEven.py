
CheckEven = lambda No: No%2==0

def main():
    No = int(input("Enter a number: "))
    c = CheckEven(No)
    print(c)

if __name__=="__main__":
    main()