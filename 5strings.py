a = "Hello, World!"
print('Character at index 1:', a[1], a)

txt = "The best things in life are free!"
print('Hello :', txt)   
print('Length of the txt string :', len(txt))


if "free" in txt:
  print("Yes, 'free' is present.")

if "expensive" not in txt:
    print("No, 'expensive' is NOT present.")

print('Uppercase :', txt.upper())
print('Lowercase :', txt.lower())
print('Remove Whitespace :', txt.strip())
print('Replace :', txt.replace("free", "expensive"))
print('Split :', txt.split(","))
print('Split :', txt.split(" "))
name = "John Kabir Khan"
print(name)
print(name[0:4])
print(name[:4]) 
print(name[5:])
print(name[5:10])
print(name[-4:-1])
print(name[-4:])


a = " Hello, World! "
print(a.strip()) # returns "Hello, World!" 
print(a.lower()) # returns "hello, world!"
print(a.upper()) # returns "HELLO, WORLD!"
print(a.replace("H", "J")) # returns "Jello, World!"
print(a.split(",")) # returns [' Hello', ' World! ']
print(a.split(" ")) # returns ['Hello,', 'World!']



fname = input("Enter your First Name : ")
age = input("Enter your Age : ")
print (f"Hello Mr {fname}, you are {age} years old.")
salary = input("Enter your Salary : ")
print(f"Hello Mr {fname}, you are {age} years old and your salary is {float(salary):.2f}.")


