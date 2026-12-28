Minimum = lambda A,B: A if A<B else B

def main():
    A = int(input("Enter first number: "))
    B = int(input("Enter second number: "))
    c = Minimum(A,B)
    print("Minimum Number: ",c)

if __name__=="__main__":
    main()