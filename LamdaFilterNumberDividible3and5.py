
Div = lambda a:(a%3==0 and a%5==0)

def main():
    A = int(input("Enter number of elements: "))
    L = []
    for no in range(A):
        no = int(input("Enter element: "))
        L.append(no)
    print("List of Elements: ",L)

    FData = list(filter(Div,L))
    print("List of Numbers Divisible by 3 and 5:",FData)

if __name__=="__main__":
    main()