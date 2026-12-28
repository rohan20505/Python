
Even = lambda a:a%2==0

def main():
    A = int(input("Enter Number of Elements: "))
    L = []
    for no in range(A):
        no = int(input("Enter Element: "))
        L.append(no)
    print("List of Elements: ",L)

    FData = list(filter(Even,L))
    print("List of Count of Even Element is:",len(FData))

if __name__=="__main__":
    main()