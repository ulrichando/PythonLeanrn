score = int(input("Enter your score:"))
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
else:
    print("C")


grade = "Pass" if score >= 60 else "Fail"
print(grade)
