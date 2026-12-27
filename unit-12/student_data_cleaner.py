name = " adebola AlaseyorI "
email = " Adebola.alaseyORI@GMAIL.COm "
address = " 20, Kilimanjaro Free Street, Jaguar area, LaGOS, NigERIa "
phone = " +234-601-234-5678 "

# Clean each field of the messy data
cleaned_name = name.strip().title()
cleaned_email = email.strip().lower()
cleaned_address = address.strip().title()
cleaned_phone = phone.strip().replace("-", "")

# Display cleaned student profile
print(f"Name: {cleaned_name}")
print(f"Email: {cleaned_email}")
print(f"Address: {cleaned_address}")
print(f"Phone: {cleaned_phone}")
