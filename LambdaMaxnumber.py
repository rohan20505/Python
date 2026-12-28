Max = lambda A,B: A if A>B else B

def main():
    A = int(input("Enter first number:"))
    B = int(input("Enter second number:"))
    R = Max(A,B)
    print("Max number:",R)

if __name__=="__main__":
    main()