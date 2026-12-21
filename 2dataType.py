x = "Hello World"
print('Type of x string :', type(x))
x = 20
print('Type of x integer :', type(x),  x)
x = 20.5
print('Type of x float :', type(x), x)
x = 1j
print("Type of x complex :", type(x), x)
x = ["apple", "banana", "cherry"]
print("Type of x list :", type(x), x[0], x[1], x[2])
x = ("apple", "banana", "cherry")
print("Type of x tuple :", type(x), x[1])
x = {"name": "John", "age": 36}
print("Type of x dictionary :", type(x), x["name"], x["age"])
x = range(6)
print("Type of x range :", type(x), x)
x = {"apple", "banana", "cherry"}
print("Type of x set :", type(x), x, x.add("orange"), x, x.pop())
x = frozenset({"apple", "banana", "cherry"})
print("Type of x frozenset :", type(x), x)
