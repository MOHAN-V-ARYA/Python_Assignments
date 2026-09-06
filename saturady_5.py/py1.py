#debugging  
#default python debugger pdb

# def cal_avg(num):
#     assert len(num) > 0 ," : List should not be empty : "
#     return sum(num)/len(num)

# num=[1,2]
# print(cal_avg(num))

#loging it is a module records niformation about program execution unlike print() 

# import logging

# logging.basicConfig(
#     level=logging.DEBUG,
#     format="%(levelname)s: %(message)s"
# )

# logging.debug("Program started")

# age = int(input("Enter the number: "))

# logging.info(f"Age entered: {age}")

# if age < 18:
#     logging.warning("Age is below eligibility")
# logging.debug("Program completed")

import pdb as m
num=[1,2,3,4,5]

total=0
for i in num:
    total+=i
avg=total/len(num)

print("avg : ",avg)
m.set_trace()