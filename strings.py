#strings
text = "Hello World"

print(text.upper())
print(text.lower())
print(text.title())
print(text.capitalize())

email="abdul@gmail.com"

print(email.startswith("abdul"))
print(email.endswith("gmail.com"))
print("gmail"in email)
print(email.find("@"))

name =" abdul "
print(name.strip())
print(name.lstrip())
print(name.rstrip())

address = "Bengaluru,Karnataka,India"

print(address.replace("Bengaluru","Karnataka"))
print(address.split(","))

guest_name = " ravi sharama "

#clean and format
clean_name= guest_name.strip().title()
print(f"welcome{clean_name}!")

