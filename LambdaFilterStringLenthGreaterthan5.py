Len = lambda a: len(a)>5

def main():
    A = int(input("Enter Number of String: "))
    L = []
    for s in range(A):
        s = input("Enter String: ")
        L.append(s)
    print("List of String:",L)

    FData = list(filter(Len,L))
    print("List of String having length greater than 5: ",FData)

if __name__=="__main__":
    main()