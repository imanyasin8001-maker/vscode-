#age and name
name=input("Enter your name : ")
age=input("Enter your age : ")
print("hello",name,"your age is",age)
#swaping value of variables
a=5
b=10
a,b=b,a
print("after swaping/n")
print("a=",a)
print("b=",b)
#area of circle  in pair2
import math
radius = float(input("Enter the radius of the circle: "))
area = math.pi * (radius ** 2)
print("The area of the circle is:", area)
#height into meters
h=float(input("Enter your height in cm = "))
height = float(h/100)
print("your heigt in meters is = ",height)
#even or odd
n=input("Enter a number = ")
if n%2 == 0:
    print("/n its an even number")
else:
    print("/n its an odd number")