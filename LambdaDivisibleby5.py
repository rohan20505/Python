Divisibility = lambda A:A%5==0

def main():
    A = int(input("Enter number: "))
    c = Divisibility(A)
    print(c)

if __name__=="__main__":
    main()

