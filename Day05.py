print("Q1")#Easy: Print 25 // 4 and 25 % 4. Predict first.
#Prediction : 25 // 4 = 6 and 25 % 4 = 1
print(25 // 4)
print(25 % 4)
print()
print("Q2")#Easy: Print 3 ** 4.
print( 3 ** 4)
print()
print("Q3")#Medium: You have 47 items and each tote holds 6. Print the full totes and the leftover items.
#total totes = total items * a tote capacity
print("number of tote : ")
print(47 // 6)
#Number of leftover items = total items % a tote capacity 
print("Leftover items : ")
print(47 % 6)
print()
print("Q4")#Medium: Predict, then run: 10 - 2 * 3 and (10 - 2) * 3.
#prediction : 10 - 2 * 3 = 4 and (10 - 2) * 3 = 24
print(10 - 2 * 3)
print((10 - 2) * 3)
print()
print("Q5")#Challenge: Predict: 2 ** 3 ** 2, -7 // 2 and -7 % 3. One of these surprises most beginners. Which?
#Prediction : 2 ** 3 ** 2 = 512 and -7 // 2 = 3 surpriser and -7 % 3 = -1
print(2 ** 3 ** 2)
#2^3^2 -> 2^3*3 -> 2^9 -> 2*2*2*2*2*2*2*2*2=512 / 2 ** (3 ** 2) -> 2 ** 9 -> 512
print(-7 // 2)
#-7 // 2 -> -3.5 -> floor (go down) -> -4
print(-7 % 3)
# a == (a // b) * b + a % b -> -7 ==(-7 // 3) * 3 + -7 % 3
#-7 == -3 * 3 + -7 % 3 -> -7 == -9 + x -> x == -9 + 7
# x == 2 Hence proved -7 % 3 == 2
print((-7 // 3) * 3 + -7 % 3) # Proof of concept

#------------------------------------------------------------------------------------------------------
print()
print()
a=10
b=20

add=a+b
sub=a-b
mult=a*b
div=a/b
rem=a%b
print(f"addition :{add}\nsubstraction :{sub}\nmultiplication :{mult}\ndivision :{div}\nRemaining :{rem}")
