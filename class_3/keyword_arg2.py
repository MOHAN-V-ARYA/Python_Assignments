def student(*students,**details):
    print("Subjects :")
    for subject in subjects:
        print("-",subject)
    print("\n Stuidents Details : ")
    for key, value in details.item():
        print(key, ":",value)

student("Python","DBMS","SDLC")