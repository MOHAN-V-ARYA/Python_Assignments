#print hallow rectangle 
h=10
w=20
def pattern(s,h,w):
    assert h>2,"more than 2 "
    assert w>2,"more than 2 "
    for i in range(0,h):
        for j in range(0,w):
            if (i == 0 or i == h-1 or j==0 or j== w-1):
                print(s,end="")
            else:
                    print(" ",end="")

        print("\n")
for i in range(0,3):
    pattern('M',3,5)
    pattern('*',2,8)
    pattern('#',10,5)