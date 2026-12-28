
odd = lambda no:no%2!=0

def main():
    A = int(input("Enter Number of Elements: "))
    L = []
    for no in range(A):
        no = int(input("Enter Element: "))
        L.append(no)
    print("List of Elements: ",L)

    FData = list(filter(odd,L))
    print("List of Odd Elements: ",FData)

if __name__=="__main__":
    main()