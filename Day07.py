print("Q1. Easy: age = 22. Print age == 22 and age > 30.")
age=22
print(age==22)
print(age>30)
print()
print("Q2. Easy: Print 10 != 10 and 10 >= 10.")
print(10!=10)
print(10>=10)
print()
print('Q3. Medium: Predict, then run: "apple" == "Apple", "a" < "b", 5 == 5.0.')
# Prediction : "apple" == "Apple" will be false coz letter a and A has differant character code
# "a" < "b" will be true coz b has greater character code 98 than a that is 97
#5 == 5.0 will be true coz int-float comparison is possible in python
print("apple" == "Apple")
print("a" < "b")
print(5 == 5.0)
print()
print("Q4. Medium: price = 250. Print 200 < price < 300.")
price=250
print(200 < price < 300)
print()
print("Q5. Challenge: Predict \"10\" == 10, \"10\" > 5 and \"Z\" < \"a\". One gives an error. Which one, and is it syntax or runtime? (The other two lines won't print if the error line runs first, so test them one at a time.)")
#Prediction : "10" == 10 will be False , "10" > 5 will be TypeError
#Prediction : "z"(122) < "a"(97) will be false coz of character code
print("10" == 10)
#print("10" > 5)
print("z" < "a")

#---------------------------------------------------------------------------------------
