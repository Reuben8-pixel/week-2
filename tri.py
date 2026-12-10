
import math
print("1.area of right angled traingle")
print("2.area of equilateral triangle")
print("3. area of scalene triangle")
choice=int(input("enter your choice of area "))

match choice:   
 case 1:
              h=float(input("enter height"))
              b=float(input("enter breadth"))
              area=0.5*b*h
              print(area)
 case 2:
                a=float(input("enter a side:"))
                area=(math.sqrt(3)/4)*a 
                print(area)
                
 case 3:
                a=float(input("enter side a "))
                b=float(input("enter side b "))
                c=float(input("enter side c "))
                s=float(input("enter side s "))
                area = (s * (s - a) * (s - b) * (s - c)) ** 0.5
                print(area)
 case 4: 
                print("INVALID")               