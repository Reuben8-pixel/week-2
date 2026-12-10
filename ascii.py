name=input("hello what is your name")

print(f"hi {name} , i ill show you the ASCII values of a character")
feedback=input(f"do you want to continue {name}")
if feedback == "yes":
                ascii=input("enter your ascii value")
                print(f"here we go {name}, your required ascii value ",ord(ascii))
else :
                print(f"i like your attitude {name}")      
                         