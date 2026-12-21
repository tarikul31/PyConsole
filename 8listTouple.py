thislist = ["apple", "banana", "cherry"]
print(thislist)

newList = list(("apple", "banana", "cherry"))
print(newList)

thislist = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]
thislist[1:3] = ["blackcurrant", "watermelon"]
print(thislist)

thislist = ["apple", "banana", "cherry"]
thislist[1:3] = ["watermelon"]
print(thislist)

thislist = ["apple", "banana", "cherry"]
tropical = ["mango", "pineapple", "papaya"]
tropical2 = ["mango2", "pineapple2", "papaya2"]
thislist.extend(tropical)
thislist.extend(tropical2)

print(thislist)