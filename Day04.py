print("Q1")#Easy: int("50") + 10. Predict, then print.
#Prediction : int("50") will turn stering 50 into int 50
print(int("50") + 10)
print()

print("Q2")#Easy: Fix "Age: " + 22 using str().
print("age:" + str(22))
print()

print("Q3")#Medium: Print int(7.9), float("3"), str(3.0) with their type().
print(int(7.9)," ",type(int(7.9)))
print(float("3")," ",type(float("3")))
print(str(3.0)," ",type(str(3.0)))
print()

print("Q4")#Medium: Predict bool(0), bool(""), bool("False"), bool(5).
#predction : bool(0) = False , bool("") = false , bool("False") = False ,bool(5) = True
print(bool(0))
print(bool(""))
print(bool("False"))
print(bool(5))
print() 

print("Q5")#Challenge: Predict which line errors, and whether it is syntax or runtime: int("12"), int("1.5"), int(1.5).
#Prediction : int("12")= No Error , int("1.5") = Runtime error ,casting float stored as string in int , int(1.5)=no error
print(int("12"))
print(int("1.5"))
print(int(1.5))