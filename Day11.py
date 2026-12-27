print("Q1. Easy: Ask the user for a number. If it is greater than 10, print Big. Otherwise print Small.")
print()
num=int(input("Enter an number :"))
if num > 10 :
    print("Big number.")
else :
    print("Small")
print()
print("Q2. Easy: Ask for a marks value. Print Pass if it is 40 or more, else Fail.")
print()
mark=int(input("Enter your marks :"))
if mark >= 40 :
    print("Congratulation , You are pass !")
else :
    print("Oops ,You are fail !")
print()     
print("Q3. Medium: Ask for a number. Print Positive, Negative, or Zero using if, elif and else.")
num = int(input("Enter Number :"))
if num < 0 :
    print("Number is negative !")
elif num == 0 :
    print("Number is zero !")
elif num < 0 :
    print("Number is positive !")
else :
    print("Invalid value enterd ,Try again !")
print()
print("Q4. Medium: Ask for a price. Give a 10 percent discount if the price is over 1000, and print the final price. Predict the result for 1200 and 800.")
price = int(input("Enter price : "))
# Prediction : 1200 - 120(10% discount)=1080 & 800-80(10% disount)=720
if price > 1000 :
    final_price = price * ((100 - 10)/100)
    print(f"Final price :{final_price}")
print()
print("Challenge: Predict the output of these two versions, then run both and explain the difference:")
print("Version 1")
#PRediction : A and B 
x = 75
if x > 50:
    print("A")
if x > 70:
    print("B")

print("Version 2")
#Prediction : A
x = 75
if x > 50:
    print("A")
elif x > 70:
    print("B")
#Explaination:in version 1 it will print A and B coz both are if statement and PVM do not
#find else block and in version 2 if found true and if PVM found if block true it wont
#run elif part even if it is true of false , only if both arre if blocks both will run