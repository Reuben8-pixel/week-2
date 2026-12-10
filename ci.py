import math
name=input("welcome , please enter your name:")
print("hello",name)
feedback=input("do you want me to display  your compound interest")
if feedback=="yes":
        
        p=float(input(f"{name},enter your principal"))
        r=float(input(f"{name},enter rate of interest"))
        t=float(input(f"{name},enter your timeperiod"))
        ci=int((p * (1 + r / 100) ** t)-p)
        print(f"{name},your compound interest will be:",ci)
else:
        print("thank you")