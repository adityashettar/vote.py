age=int(input("enter your age:"))
if age<0:
    print("invalid age! please enter a valid number:")
if age<18:
    print("you are not elgibility to vote yet must be 18 or older.")
else:
    print("you are elgibility to vote:")