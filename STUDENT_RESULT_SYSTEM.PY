s = input("enter the student name: ")
r = int(input("enter the roll no.: "))
m1 = int(input("enter 1st subject marks: "))
h1 = int(input("enter 2nd subject marks: "))
e1 = int(input("enter 3rd subject marks: "))
a = int(input("enter the attendance of student: "))

if m1 < 0 or m1 > 100 or h1 < 0 or h1 > 100 or e1 < 0 or e1 > 100:
  print("invalid marks")
else:
  total = (m1 + h1 + e1 )
  percentage = (total/3)
  higest = max(m1, h1, e1)
  print(total, percentage, higest)

  if percentage >= 90:
    grade = "A+"
  elif percentage >= 75:
    grade = "B+"
  elif percentage >= 60:
    grade = "C+"
  elif percentage >= 40:
    grade = "D+"
  else:
    grade = "fail"

  print("grade:", grade)

  if m1 >= 40 and h1 >= 40 and e1 >= 40:
    if a >= 75:
      result = "pass"
    else:
      result = "detained"
  else:
    result = "fail"

print("\n------ RESULT CARD ------")
print("name         :", s)
print("rollno.      :", r)
print("total        :", total, "/300")
print("percentage   :", round(percentage, 2), "%")
print("higest       :", higest)
print("grade        :", grade)
print("attendance   :", a, "%")
print("result       :", result)
