a=50
b=30
if a>b:
    print(f"a is greater than b {a} > {b}")
else:
    print(f"b is greater than a {b} > {a}")

b = "30"
print(bool(b))    

x = "Hello"
y = 15
z = 0
print(f" x value: {x}, bool(x): {bool(x)}" )
print(f" y value: {y}, bool(y): {bool(y)}" )
print(f" z value: {z}, bool(z): {bool(z)}" )

def myFunction(x) :
  return bool(x)

print(f" myFunction(1): {myFunction(1)}")
print(f" myFunction(0): {myFunction(0)}")