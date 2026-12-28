def Task(A,B,C):
    if A>B and A>C:
        return A
    elif B>A and B>C:
        return B
    else:
        return C


Greatest = lambda A,B,C: Task(A,B,C)

def main():
    A = int(input("Enter First Number: "))
    B = int(input("Enter Second Number: "))
    C = int(input("Enter Third Number: "))
    D = Greatest(A,B,C)
    print("Greatest Number: ",D)

if __name__=="__main__":
    main()
