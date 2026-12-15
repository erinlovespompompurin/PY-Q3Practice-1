from pyscript import display 
from js import prompt

"""""
userinput = int(prompt("Enter a number:"))

if userinput > 0:
   pass #display("It is a number")
else:
    display("thats not a number po")
""""" 

"""""
light = str(prompt("Enter the color of the stoplight"))
L= light

if L == "green":
    display("Go")

elif L == "yellow":
    display("Slow")

else:
    display("Stop")

"""
"""""
userinput = int(prompt('Enter a number: '))
if userinput > 0:
    display("It is positive")
elif userinput == 0:
    display("It is zero")
else:
    display("It is negative")
"""""

"""""
x=4
y=4
z=8
if x==z and y==z:
    display("x equals to y")
elif x>y and y>z:
    display("y is greater than z")
else:
    display("y is less than z")
"""""
"""""
day_ofdec = int(prompt("Enter a date in December"))


if day_ofdec == 15:
    display("Happy Tuesday!")

else:
    display("Sorry, but thats not a valid date in December")
"""""
