# with open("data.txt", "w") as file:
#     print(file.fileno())
#     file.seek(0)
#     file.write("Hello python")
#     print(file.fileno())
#     file.truncate()


# with open("data.txt", "r+") as file:
#     file.seek(0)
#     file.write("Hi")
#     file.truncate()
#     print(file.fileno())

class InvalidAgeError(Exception):
    pass


try:
    age = int(input("Enter age: "))

    if age < 18:
        raise InvalidAgeError("Age must be 18 or above")

    print("Eligible to vote")

except ValueError:
    print("Please enter a valid number")

except InvalidAgeError as e:
    print(e)

finally:
    print("Program execution completed")
    print("Program execution completed")