# class Student:

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age


# student1 = Student("Mohan", 22)
# student2 = Student("Rahul", 23)

# print(student1.name)
# student1.name="mmmmmmmmmmmmmmm"
# print(student1.name)
# print(student1.age)

# print(student2.name)
# print(student2.age)

# class Student:

#     def __init__(self, name, age,marks):
#         self.name = name
#         self.age = age
#         self.marks=marks

#     def display(self):
#         print("Name:", self.name)
#         print("Age:", self.age)
#         print("Age:", self.marks,"\n")


# student1 = Student("Mohan", 22,88)
# student2 = Student("mmmmmm", 30,99)

# student1.display()
# student2.display()

# class Animal:

#     def eat(self):
#         print("Eating")


# class Dog(Animal):

#     def bark(self):
#         print("Barking")


# d = Dog()

# d.eat()
# d.bark()


class Numbers:

    def __init__(self):
        self.num = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.num <= 5:
            value = self.num
            self.num += 1
            return value
        else:
            raise StopIteration


numbers = Numbers()

for n in numbers:
    print(n)