print("Q1")#Easy: Ask the user's name and city. Print Hello <name> from <city>.
name=input("Enter your Name :")
city=input("Enter your city :")
print(f"hello {name} from {city}")
print()
print("Q2")#Easy: Print 10, 20, 30 on one line separated by ,  using sep.
print("10","20","30", sep=",")
print()
print("Q3")#Medium: Ask for two numbers, and print their sum. Predict what happens without int(). For example, typing 5 and 3.
 #Prediction : Input always return str so string + string will print NumberoneNumbertwo
numOne=input("Enter first digit :")
numTwo=input("Enter second digit :")
print(numOne + numTwo)            
print("Q4")#Medium: Ask for price and quantity. Print the total using an f-string.
price=int(input("Enter price :"))
qty=int(input("Enter qty :"))
print(f"Total price of {qty} is = {price * qty}")
print()
print("Q5")#Challenge: Predict the output, then run:
#Predict : As we know in pythone input always return str so this will also print <class str>
a = input("First: ")
b = input("Second: ")
print(a + b)
print(type(a))
print()
print("Q6")#What type does input() always return?
#Input always return str in python.
print()
print("Q7")#What do sep and end do in print()?
#sep- sep is used to add symbol in characters we print
#end- end is used to on same line
print()
print("Q8")#Why is int(input("Age: ")) written in one line, and what does each part do?
#int used because input always return str so we need to typecast str into int using int()
#input() is used to take input value from user 

#--------------------Input Test---------------------
#test input with int with input abc

check=int(input("enter value:"))
