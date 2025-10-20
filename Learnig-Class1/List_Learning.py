heros=["Vishnu","Raj","nag","Uppi","Govinda","Krishna"]

#print(heros.count("nag"))
heros.append("heman")
heros.insert(2,"kumar")
heros.remove("heman")
#heros.clear()
heros.pop()
print(heros.index("nag"))

print("ck" in heros)
print(heros.__sizeof__())
heros.sort()


print(heros)

number=[1,22,30,41,5,66,17,8,91]
number2=number.copy()
print(number2)
number.sort()
number.reverse()
number.copy()

print(number)

heros.extend(number)
print(heros)