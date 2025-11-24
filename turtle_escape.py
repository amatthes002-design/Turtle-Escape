import turtle
import random

turtle.setup(600,600)                
wn = turtle.Screen()                 
wn.title("Handling keypresses!")    
wn.bgcolor("white")             
tess = turtle.Turtle()              
maze_maker = turtle.Turtle()
wall_length = 50
width = 5
maze_maker.pensize(5)
maze_maker.speed(0)
#timer
font_setup = ("Arial", 40, "normal")
timer = 30
counter_interval = 1000   
timer_down = False
counter =  turtle.Turtle()
counter.penup()
counter.goto(225,225)
counter.pendown()
tess.shape("turtle")
def countdown():
  global timer, timer_down
  counter.clear()
  if timer <= 0:
    counter.penup()
    counter.goto(-50,-50)
    counter.pendown()
    counter.write("Time's Up", font=font_setup)
    timer_down = True
  else:
    counter.write("Timer: " + str(timer), font=font_setup)
    timer -= 1
    counter.getscreen().ontimer(countdown, counter_interval) 

min_door_size = 20
max_door_size = 80

wall_gap = 25
for i in range(25):
   wall_spread = random.randint(min_door_size,max_door_size)
   
   

for i in range(25):
   wall_section = random.randint(15,wall_length-20)
   
   maze_maker.forward(wall_section)
   maze_maker.penup()
   maze_maker.forward(wall_spread)
   maze_maker.pendown()
   maze_maker.forward(wall_length-(wall_section-wall_spread))
   maze_maker.right(90)
   wall_length+=15
tess.penup()
tess.goto(50,-100)   

   
# The next four functions are our "event handlers".
def h1():
   tess.forward(10)

def h2():
   tess.left(45)

def h3():
   tess.right(45)

def h4():
    wn.bye()                        


wn.onkey(h1, "Up")
wn.onkey(h2, "Left")
wn.onkey(h3, "Right")
wn.onkey(h4, "q")

# Now we need to tell the window to start listening for events,
# If any of the keys that we're monitoring is pressed, its
# handler will be called.
wn.ontimer(countdown, counter_interval) 
wn.listen()
wn.mainloop()