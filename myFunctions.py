import turtle
bob = turtle.Turtle()

def flower1(x,y,c,size):
  jump(x,y)
  bob.color(c)
  for times in range(50):
    bob.left(36)
    bob.circle(size)


def jump(x,y):
  bob.penup()
  bob.goto(x,y)
  bob.pendown()
