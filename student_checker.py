print("-"*40)
print("STUDENT GRADE AND SCHOLARSHIP CHECKER")
print("-"*40)
name=input("Enter the name of student:-")
age=int(input("Enter age:-"))
maths=float(input("Enter marks in mathematics:-"))
english=float(input("Enter marks in english:-"))
python=float(input("Enter marks in python:-"))
chemistry=float(input("Enter marks in chemistry:-"))
physics=float(input("Enter marks in physics:-"))
total=maths+english+python+chemistry+physics
percentage=total/5
print("------RESULT------")
print("Name:-",name)
print("Age:-",age)

print("total marks:-",total)
print("percentage:-",percentage,"%")
if percentage>=90:
    print("grade=A")
    print("scholarship:-Eligible")
elif percentage>=80 and percentage<90:
    print("grade=B")
    print("scholarship:-Eligible")
elif percentage>=70 and percentage<80:
    print("grade=C")
    print("scholarship:-Not Eligible")
elif percentage >=60 and percentage<70:
    print("grade=D")
    print("scholarship:- Not eligible")
else:
    print("grade=F")
    print("NO SCHOLARSHIP")