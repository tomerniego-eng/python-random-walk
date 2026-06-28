import random
import turtle

position = {
    "x": 0,
    "y": 0
}

path_history = [{"x": 0, "y": 0}]

no_steps = int(input("Enter number of steps: "))

for step in range(no_steps):
    direction = random.choice(["N", "S", "E", "W"])
    if direction == "N":
        position["y"] += 1
    elif direction == "S":
        position["y"] -= 1
    elif direction == "E":
        position["x"] += 1
    else:
        position["x"] -= 1
    path_history.append({"x": position["x"], "y": position["y"]})

screen = turtle.Screen()
t = turtle.Turtle()

for step in path_history:
    t.goto(step["x"] * 20, step["y"] * 20)

turtle.done()

