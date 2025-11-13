from myFunctions import *
from random import randint
turtle.colormode(255)
turtle.tracer(False)

bob.speed(0)
bob.width(2)

turtle.bgcolor("black")
num = randint(5,50)

for times in range( num ):
  r = randint(0, 255)
  g = randint(0, 255)
  b = randint(0, 255)
  c = (r,g,b)
  x = randint(-300, 300)
  y = randint(-300, 300)
  radius = randint(5, 30)
  flower1(x,y,c,radius )
  jump(x,y)
