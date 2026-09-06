print("Hii")

# def fact(n,result=1):
#     if n==0:
#          print(f"fact{n,result}")
#         return result
#     print(f"fact{n,result}")
#     return fact(n-1,result*n)
# print(fact(5))

def sum_of_n(n,result=0):
    if n==0:
        print(f"sum_of_n{n,result}")
        return result
    print(f"sum_of_n{n,result}")
    return sum_of_n(n-1,result+n)

n=5
print(f"sum of {n} is = {sum_of_n(n)}\n")



# def fib_tail(n, a=0, b=1):
#     if n == 0:
#         print("n = ",n, "Result = ",a)
#         return a
#     if n == 1:
#         print("n = ",n, "Result = ",b)
#         return b

#     print("n = ",n, "Result = ",a+b)
#     return fib_tail(n - 1, b, a + b)
# print(fib_tail(3)) 


