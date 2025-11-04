import sys

if len(sys.argv)==3:
    script_name=sys.argv[0]
    name=sys.argv[1]
    roll_no=sys.argv[2]
    print("User provided input values : ")

else:
    script_name=sys.argv[0]
    name="Ansar"
    roll_no="023"
    print("No input giveen -- Using default values : ")


print("Script Name :", script_name)
print("Student Name :",name)
print("Roll Number :",roll_no)
