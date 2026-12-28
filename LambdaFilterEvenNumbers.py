
Even = lambda no: no%2==0

def main():
    A = int(input("Enter Number of elements: "))
    L = []
    for no in range(A):
        no = int(input("Enter Element: "))
        L.append(no)
    print("List of Elements: ",L)

    FData = list(filter(Even,L))
    print("List of Even numbers: ",FData)

if __name__=="__main__":
    main()