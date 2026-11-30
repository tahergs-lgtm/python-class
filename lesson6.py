import turtle

screen = turtle.Screen()
screen.bgcolor("lightblue")
screen.title("Turtle Graphics Example")


board = turtle.Turtle()
board.speed("fastest")
board.hideturtle()

colors=["red", "green", "blue", "yellow", "purple", "orange"]
for i in range(6):
    board.color(colors[i])
    board.width(2)
    board.forward(i * 2)
    board.right(91)

turtle.done()