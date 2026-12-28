
square = lambda no:no**2

def main():
    A = int(input("Enter Number of Elements: "))
    L = []
    for no in range(A):
        no = int(input("Enter number: "))
        L.append(no)
    print("List of elements: ",L)

    MData = list(map(square,L))
    print("List of Square number is:",MData)

if __name__=="__main__":
    main()