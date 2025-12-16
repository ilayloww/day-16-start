"""import turtle
# Or you can write it as from turtle import Turtle, Screen
timmy = turtle.Turtle()
# if a function is tied to an object is called method, there is a differences. They are not the same thing
print(timmy)
timmy.shape("turtle")
timmy.color("chartreuse4")
turtle.forward(100)

my_screen = turtle.Screen()
print(my_screen.canvheight)
my_screen.exitonclick()"""

from prettytable import PrettyTable

ilayda = PrettyTable()
ilayda.add_column("Pokemon İsimleri", ("Pikachu", "Charizar", "Squirtle"))
ilayda.add_column("Type", ("Fire", "Water", "Air"))
ilayda.align = "l"
print(ilayda)