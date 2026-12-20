#Date : 20/12/2026

print("Problem 1: Ask the user for their name and two numbers. Print the name, the sum of the two numbers as a whole number, and whether the first number is greater than the second.")
print()
name=input("Enter Name :")
num_one=int(input("Enter 1st Number :"))
num_two=int(input("Enter 2nd Number :"))

sum=num_one + num_two

print(f"Name :{name}")
print(f"Sum :{sum}")
print(f"num_one is greater than num_two :{num_one>num_two}")
print()
print()
print("Problem 2: Ask the user for a price and a quantity. Calculate the total price, the number of full boxes if each box holds 6 items, and the number of items left over. Print all three with labels, using an f-string.")
print()
price=int(input("Enter Price :"))
quantity=int(input("Enter Quantity :"))
total_price=price * quantity
print(f"Total price of {quantity} items is {total_price}")
num_of_boxex=quantity//6
left_items=quantity % 6
print(f"Total number of boxex needed to hold {quantity} items is {num_of_boxex} and {left_items} will be left")