name = input("What is your name? ").strip().title()
age = int(input("How old are you? "))
country = input("What is your country of origin? ").strip().title()
gpa = float(input("What is your GPA as at last semester? "))

print("--------------------")
print( "Registration Form"  )
print("--------------------")

print(f"Name: {name}")
print(f"Age: {age}")
print(f"Country: {country}")
print(f"GPA: {gpa:.2f}")
print("--------------------")

