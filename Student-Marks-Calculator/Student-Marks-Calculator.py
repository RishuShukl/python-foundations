print("hello \n please enter your marks of subject 1");
input_marks = int(input());
print("please enter your marks of subject 2");
input_marks2 = int(input());    
print("please enter your marks of subject 3");
input_marks3 = int(input());
print("please enter your marks of subject 4");
input_marks4 = int(input());
print("please enter your marks of subject 5");
input_marks5 = int(input());
marks=[input_marks, input_marks2, input_marks3, input_marks4, input_marks5]
total_marks=sum(marks)
print(f"the total of your marks is {total_marks}")
percentage=total_marks/500*100
print(f"your percentage is {percentage}")
print(f"your maximum and minimum marks are {max(marks)} and {min(marks)}")
if 100>= percentage >=90 :
   print("Grade A+ \nExcellent work")
elif 90>percentage>=80:
   print("Grade A \nVery good, keep up the good work")
elif 80>percentage>=70:
   print("Grade B+ \nGood, you can do better")
elif 70>percentage>=60:
   print("Grade B \nGood, you can do better")
elif 60>percentage>=50:
   print("Grade C+ \nPlease improve")
elif 50>percentage>=40:
   print("Grade C \nPlease improve")
elif 40>percentage>=33:
   print("Grade D \nWork a lot harder")
else: 
   print("Grade F \n Sorry you have failed")
print("We pray for your bright and better future")
   

    

