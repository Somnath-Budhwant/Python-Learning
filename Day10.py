print("Q1. Easy: Print 'a' in 'Somnath' and 'S' in 'Somnath'.")
print(f'"a" in "Somnath" :{"a" in "Somnath"}')
print(f'"S" in "Somnath" : {"S" in "Somnath"}')
print()
print("Q2. Easy: Print 5 not in [1, 2, 3] and 7 in [7, 8].")
print(f'5 in [1, 2 , 3] : {5 not in [1, 2 , 3]}')
print(f'7 in [7 , 8] : {7 in [7 , 8]}')
print()
print('Q3. Medium: Predict, then run: "Pune" in ["Pune", "Mumbai"], "pune" in ["Pune"], "name" in {"name": 1}.')
print(f'"Pune" in ["Pune" , "Mumbai"] : {"Pune" in ["Pune" , "Mumbai"]}') #Prediction : true
print(f'"pune" in ["Pune"] : {"pune" in ["Pune"]}') #Prediction : false , Case matters
print("name" in {"name" : 1})
print("Q4. Medium: x = [5], y = [5], z = x. Predict, then run: x == y, x is y, x is z, z is x.")
x = [5]
y = [5]
z = x
print(f"x == y : {x == y}") #Prediction : true same items/values
print(f"x is y : {x is y}") #Prediction : False two differant objects
print(f"x is z : {x is z}") #Prediction : true
print(f"z is x : {z is x}") #Prediction : true
print()
print("Q5. Challenge: Predict which line raises an error and why, then test each line alone:")
#print(f"3 in 30 : {3 in 30}") #Prediction : This line will throw an Runtime TypeError coz
# 3 is digit and 30 is also digit we need digit and collection to get answer
print(None is None) #True coz same entity