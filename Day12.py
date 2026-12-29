print('Q1. Easy: Ask for a number. If it is positive, check if it is even or odd, and print the result. If it is not positive, print "Not positive".')
number = int(input("Enter Number :"))
if number > 0 :
    if number%2==0 :
        print(f"Number {number} is Even!")
    else :
        print(f"Number {number} is Odd")
elif number==0 :
    print("Zero is even number!")
else :
    print(f"Number {number} is Negative!")
print()
print('Q2. Easy: Ask for age and whether the person is a student (yes or no). If the age is 18 or more and student is yes, print "Student concession".')
age = int(input("Enter your age :"))
is_Student = input("Are You Student(yes/no) :")
if age >= 18 :
    if is_Student == "yes" or "Yes" :
        print("You got student concession")
    else :
        print("You are not Student ,No consession")
else :
    print("Age criteri Faild ,No consession")
print()
print('Q3. Medium: Ask for marks. If marks are 40 or more, check if they are 75 or more and print "Distinction", otherwise print "Pass". If below 40, print "Fail".')
mark = int(input("Enter your marks :"))
if mark >= 40 :
    if mark >= 75 :
        print("Distinction")
    else :
        print("Pass")
else :
    print("Failed")
print()
print('Q4. Medium: Rewrite exercise 3 using elif and and instead of nesting. Compare the two versions. Which is easier to read?')
mark = int(input("Enter your marks :"))
if mark > 100 :
    print("Wrong Entry")
elif mark >= 75 :
    print("Distinction")
elif mark >= 40 :
    print("Pass")
else :
    print("Fail")
print('Q5. Challenge: Ask for a username and a password. If the username is "admin", check the password. If the password is "1234", print "Welcome". Otherwise print "Wrong password". If the username is wrong, print "Unknown user".')
userName = input("Enter your Username :")
password = input("Enter Your Password :")

if userName == "admin" :
    if password == "1234" :
        print("~: Welcome :~")
    else :
        print("Wrong Password ,Try again!")
else :
    print("Unknown User")