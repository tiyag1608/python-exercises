# basic&logic.py

x=24 
y=15

def validate_number ():
    number = input("Enter a number")
    if x < 0:
        print("not a validate number")
    print("nice")

## start using custom module ##
x=24 
y=25
a = int(input(" enter a number "))
if a >= 20:
    print(True)
    raise("error")
else:
    print(False)



my_set = {2, 3, 4, 5, True, 1}
my_set.add("Q")

for x in my_set:
    print(x)