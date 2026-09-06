def student_details(**details):
    for key,value in details.items():
        print(key,":",value)

student_details(name="Mohan V",age=22,course="MCA",semister=3);