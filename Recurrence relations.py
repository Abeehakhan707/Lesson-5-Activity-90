def myfunction1(n):
    if(n>0):
        return
    for i in range (0,n+1):
        print("Codingal")
    myfunction1(n/2)
    myfunction1(n/3)


def myfunction2(n):
    if(n<=1):
        return
    print("Codingal")
    myfunction2(n-1)

def analyze_myfunction1():
    print("Analysis of myfunction1(n):\n")

    print("Function:")
    print("myfunction1(n) calls itself with n/2 and n/3")
    print("It also contains a loop that runs n times.\n")

    print("Recurrence Relation:")
    print("T(n) = T(n/2) + T(n/3) + Θ(n)\n")

    print("Explanation:")
    print("- Loop runs n times → Θ(n)")
    print("- Two recursive calls → T(n/2) and T(n/3)")
    print("- Linear work dominates the recursion\n")

    print("Final Time Complexity:")
    print("T(n) = Θ(n)")
    print("-" * 50)


def analyze_myfunction2():
    print("Analysis of myfunction2(n):\n")

    print("Function:")
    print("myfunction2(n) calls itself with n-1")
    print("It performs constant work in each call.\n")

    print("Recurrence Relation:")
    print("T(n) = T(n-1) + Θ(1)\n")

    print("Explanation:")
    print("- Print statement → Θ(1)")
    print("- Recursive call reduces n by 1 each time\n")

    print("Final Time Complexity:")
    print("T(n) = Θ(n)")
    print("-" * 50)


print("\nTIME COMPLEXITY & RECURRENCE RELATION ANALYSIS\n")
analyze_myfunction1()
analyze_myfunction2()
