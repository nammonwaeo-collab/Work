name = input("Enter your name : ")
age = int(input("Enter your age : "))
height = float(input("Enter your height : "))
strenght = int(input("Enter your strenght : "))
money = float(input("Enter your Money : "))
required_age = 18
required_height = 175
required_strenght = 7
required_money = 1000
if (age >= required_age) or (height >= required_height) and (strenght >= required_strenght):
    print("You are an Headhunter")
elif  (height >= required_height) or (money >= required_money):
    print("You are a Sniper")
elif (strenght < required_strenght) and (required_height >= height):
    print("You are a commander")
else:
    print("You not pass")
print("Your name is : ", name)
print("Your age is : ", age,"years")
print("Your height is : ", height,"cm")
print("Your strenght is : ", strenght)
print("Your Money is : ", money," Bath")