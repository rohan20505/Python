from functools import reduce
Max = lambda a,b:a if a>b else b

def main():
    A = int(input("Enter Number of Elements: "))
    L = []
    for no in range(A):
        no = int(input("Enter Element: "))
        L.append(no)
    print("List of Elements:",L)

    RData = reduce(Max,L)
    print("Maximum Element: ",RData)

if __name__=="__main__":
    main()