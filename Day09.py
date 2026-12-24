print("Q1. Easy: x = 10. Do x += 5, then print x.")
x=10
x += 5
print(f"x={x}")
print()
print("Q2. Easy: score = 50. Use -= 8, then *= 2. Predict the value after each step.")
score = 50
score -= 8
#Prediction : 42
print(f"Step 1 : {score}") 
score *= 2
#Prediction : 100 
print(f"Step 2 : {score}")
print()
print("Q3. Medium: total = 100. Apply //= 7, then %= 5. Predict both steps on paper.")
total = 100
total //= 7
#Prediction : 14
print(f"total : {total}")
total %= 5
#Prediction : 4
print(f"total : {total}")
print()
print("Q4. Medium: msg = 'Hi'. Use += to make 'Hi Somnath'.")
msg = 'Hi'
print(f"{msg} Somnath")
print()
print("Q5. Challenge: Predict which line fails and whether it is syntax or runtime:")
a = 5 # assigning a as label to value 5 in memory 
print(a)
a += 2 #increasing value of a by 2and assining that increased value to a again
print(a)
#b += 3 # Won't run coz b is not declared , it will throw NameError(Runtime)
#print(b)
c = 4 #assigning label c to value 4 in memory
print(c)
#c++ # Python has no ++ increment operator syntax error
print(c)
#=============================================================
print()
print()
print("Sum Test")
sum = 30
print(sum([1, 2, 3]))