print("Q1. Easy: age = 22. Print whether age >= 18 and age <= 60.")
age=22;
print(age >= 18 and age <=60)
print()
print("Q2.Easy: Print not True and not 0.")
print(not True)
print(not 0)
print()
print("Q3.Medium: Predict, then run: True and False, True or False, not (5 > 3).")
#Prediction : True and False = False ; True or False = true ; not(5 > 3) = false
print(True and False)
print(True or False)
print(not(5 > 3))
print()
print('Q4.Medium: Predict, then run: "" or "Guest", "Som" and "Pune", 0 and 5, 0 or 5.')
#Prediction : "" or "Guest" = Guest ; "Som" and "Pune" = Pune(coze of more charecters)
#Prediction : 0 and 5 = 0(False) ; 0 or 5 = 5
print("" or "Guest")
print("Som" and "Pune")
print(0 and 5)
print(0 or 5)

print("Challenge: Predict which line errors and why:")
#Prediction : False and 10/0 = False ; 10/0 and False : Zero Division Error coz python
#runs first 10/0 and this will throw ZeroDivision Error
print(False and 10 / 0)
print(10 / 0 and False)