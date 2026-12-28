from functools import reduce

Add = lambda A,B:A+B

def main():
    A = int(input("Enter Number of Elements: "))
    L = []
    for no in range(A):
        no = int(input("Enter Number: "))
        L.append(no)
    print("List of Elements: ",L)

    RData = reduce(Add,L)
    print("Addition of elements: ",RData)

if __name__=="__main__":
    main()
