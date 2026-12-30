print("Q1. Easy: Print the numbers 1 to 5, one per line, using range.")
for i in range(1 , 6):
    print(i)
print()
print("Q2.Easy: Print Hello 3 times.")
for i in range(3) :
    print("Hello")
print()
print("Q3.Medium: Print the even numbers from 2 to 10 using range with a step.")
for i in range(2,10,2):
    print(i)
print("Q4.Medium: Ask for a name. Print each letter of the name on its own line.")
name = input("Enter your name :")
for ch in name:
    print(ch)
print()
print("Q5.Challenge: Ask for a number n. Print the multiplication table of n from 1 * n to 10 * n. Predict the output for n = 3 first.")
#Prediction : n=3 ->3,6,9,12...30
n = int(input("Enter number :"))
for i in range(1 , 11)
    print(f"{i} * {n} = {i * n}")