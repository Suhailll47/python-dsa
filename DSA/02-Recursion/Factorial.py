import sys
sys.setrecursionlimit(1000)
def Factorial(n):
    assert n >=0 and int(n)==n, 'the number must be positive interger only'

    if n == 0 or n == 1:
        return 1
    return n * Factorial(n-1)


print(Factorial(4))