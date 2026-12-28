from functools import reduce
Min = lambda a,b:a if a<b else b

def main():
    A = int(input("Enter Number of Elements: "))
    L=[]
    for no in range(A):
        no = int(input("Enter Element:"))
        L.append(no)
    print("List of Elements: ",L)

    RData = reduce(Min,L)
    print("Minimum Number: ",RData)

if __name__=="__main__":
    main()