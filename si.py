
name=input("welcome , please enter your name:")
print("hello",name)
feedback=input("do you want me to displayh your simple interest")
if("feedback==yes"):
        
        p=float(input(f"{name},enter your principal"))
        r=float(input(f"{name},enter rate of interest"))
        t=float(input(f"{name},enter your timeperiod"))
        si=int(p*r*t)/100
        print(f"{name},your simple interest will be:",si)
else:
        print("thank you")