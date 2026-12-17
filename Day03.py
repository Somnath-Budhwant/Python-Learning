print("Q1")#Make one variable of each type: int, float, str, bool. Print each with type().
a=10
b=9.7
c="Somnath"
d=True
e=None

print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))
print()
print("Q2")#Easy: Print type(10), type("10") and type(10.0). Say why all three differ.

a=10
b="10"
c=10.0

print(type(a))
#here a is whole number and type of integer
print(type(b))
#here b is digit but because of it is in double quotes it is a character string
print(type(c))
#here c is float coz there is a visible decimal point after that
print()
print("Q3")#Medium: Make price = 49.5 and qty = 3. Print price * qty and its type. Predict the type first.
price=49.5
qty=3
total=price * qty
print(total)
#type will be float.
print(type(total))
print()
print("Q4")#Medium: Print "Pune" + "City", then "Ha" * 3. Predict first.
print("pune" + "city")
#it will print pune city
#Ans : punecity
print("ha" * 3)
#it will print type mismatch error
#Ans : hahaha
print()
print("Q5")#Challenge: Predict, then run, then explain each result:
#print(10 + "5")
#Prediction : Nothing will be printed coz 10 is digit and 5 is string 
#Ans : TypeError
print(True + 5)
#Here 6 will be the output coz true means 1
print(type(5 / 1))
#here output will be <class 'int'>
#Ans : Float