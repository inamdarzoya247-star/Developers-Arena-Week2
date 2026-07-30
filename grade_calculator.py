print("=" * 40)
print("        Student Grade Calculator")
print("=" * 40)

s_name = input("Enter Student Name : ")
print(f" Welcome {s_name}.")
while True:
 Marks = int(input("Enter Student Marks(0-100) : "))
 if 0 <= Marks <= 100:
    break
 else:
    print("Invalid Marks....")
    print("Enter Marks Again.")

print("=" * 40)
print("        Student Result")
print("=" * 40)
print(f"Student Name {s_name}")
print(f"Student Marks {Marks}")

def grade_calculator():
 if Marks >= 90:
    print("Grade: A")
    print("Excellent! Keep up the Outstanding Work! ")
 elif Marks >= 80:
    print("Grade: B")
    print("Very Good! Keep it up!")
 elif Marks >= 70:
    print("Grade: C")
    print("Good Job! Keep Practicing and You'll Improve.")
 elif Marks >= 60 :
    print("Grade: D")
    print("Don't give up. Work a little harder and you'll do better! ")
 else:
    print("Fail")
    print("Keep trying! Every mistake is a chance to learn.")

grade_calculator()