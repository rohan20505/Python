from functools import reduce

product = lambda a,b:a*b

def main():
    A = int(input("Enter Number of Elements: "))
    L = []
    for no in range(A):
        no = int(input("Enter Element: "))
        L.append(no)
    print("List of Elements: ",L)

    RData = reduce(product,L)
    print("Product of Elements:",RData)

if __name__=="__main__":
    main()