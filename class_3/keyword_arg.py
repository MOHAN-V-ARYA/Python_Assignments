# def student(name="Mohan V ",age=22,course="MCA"):
#     print("Name : ",name);
#     print("Age : ",age);
#     print("COurse : ",course);

# student()
#def add_print(a,b):
#     print(a+b)

# def add_return(a,b):
#     return a + b

# resullt2=add_print(30,100)
# print(resullt2)
# result1=add_return(30,100)
# print("Result of print : ",result1)
baln=100
def depo(amnt):
    global baln
    baln += amnt
depo(50)
print("Balance =",baln)