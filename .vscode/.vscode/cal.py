def add(a,b):
    return(a+b)
def subtract(a,b):
    return(a-b)
def multiply(a,b):
    return(a*b)
def devide(a,b):
    return(a/b)
def modulus (a,b):
    return a%b if b != 0 else print("number is devided by zero")

print("/nPick your choice : +,-,*,/,%")
choice=input("/nEnter any givern sign : ")
num1=float(input("Enter the first number : "))
num2=float(input("Enter the second number : "))

if choice == "+":
    print(f"Result = {add(num1,num2)}")
elif choice == "-":
    print(f"Result = {subtract(num1,num2)}")
elif choice == "*":
    print(f"Result = {multiply(num1,num2)}")
elif choice == "/":
    print(f"Result = {devide(num1,num2)}")
elif choice == "%":
    print(f"Result = {modulus(num1,num2)}")
else :
    print("Invalid Choice")


    import random

while True:
    print("You rolled:", random.randint(1, 6))
    again = input("Roll again? (y/n): ").lower()
    if again != 'y':
        break

import random

secret = random.randint(1, 20)
attempts = 0

print("I'm thinking of a number between 1 and 20!")

while True:
    guess = int(input("Take a guess: "))
    attempts += 1

    if guess < secret:
        print("Too low!")
    elif guess > secret:
        print("Too high!")
    else:
        print(f"Correct! The number was {secret}. You took {attempts} tries.")
        break



tasks = []

while True:
    print("\nTo-Do List:")
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")

    choice = input("\nChoose: [A]dd, [R]emove, [Q]uit: ").lower()

    if choice == 'a':
        new_task = input("Enter task: ")
        tasks.append(new_task)
    elif choice == 'r':
        num = int(input("Enter task number to remove: "))
        if 0 < num <= len(tasks):
            tasks.pop(num - 1)
    elif choice == 'q':
        break
    else:
        print("Invalid choice!")
user_name = "chaiaurcode"

def func():
    user_name ="chai"
    print(user_name)

print(user_name)
func()


class Car:

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def full_name(self):
        return f"{self.brand} {self.model}"

class Electriccar(Car):
    def __init_(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size

my_tesla = Electriccar("Tesla", "Model S","85KWH")
print(my_tesla.model)


my_car = Car("Toyota", "Corolla")
print(my_car.brand)
print(my_car.model)
print(my_car.full_name)

my_new_car =  Car("tata", "safari")
print(my_new_car.brand)
print(my_new_car.model)

my_newest_car = Car("bmw", "M3")
print(my_newest_car.brand)
print(my_newest_car.model)


def get_brand(self):
    return self.brand   

