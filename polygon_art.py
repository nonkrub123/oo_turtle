import turtle
import random

class Shape():
    # Initialize for other class shape attributes and method
    def __init__(self,num_sides=None,size=None,orientation=None,location=None,color=None,border_size=None,inside_repeat = 0):
        self.num_sides = num_sides
        self.size = size
        self.orientation = orientation
        self.location = location
        self.color = color
        self.border_size = border_size
        self.inside_repeat = inside_repeat

    def draw_polygon(self):
        turtle.penup()
        turtle.goto(self.location[0], self.location[1])
        turtle.setheading(self.orientation)
        turtle.color(self.color)
        turtle.pensize(self.border_size)
        turtle.pendown()
        for _ in range(self.num_sides):
            turtle.forward(self.size)
            turtle.left(360/self.num_sides)
        turtle.penup()

    def get_new_color(self):
        return (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
    
    def __set_property(self):
        # map attribute names → fallback random values
        random_info = {
            "num_sides": random.randint(3, 5),
            "size": random.randint(50, 150),
            "orientation": random.randint(0, 90),
            "location": [random.randint(-300, 300), random.randint(-200, 200)],
            "color": self.get_new_color(),
            "border_size": random.randint(1, 10),
        }

        # apply only if the attribute is None
        for name, random_value in random_info.items():
            if getattr(self, name) is None:     # check the attribute
                setattr(self, name, random_value)  # set the attribute

    
    def set_position(self,reduction_ratio):
        # # specify a reduction ratio to draw a smaller polygon inside the one above
        reduction_ratio = 0.618

        # reposition the turtle and get a new location
        turtle.penup()
        turtle.forward(self.size*(1-reduction_ratio)/2)
        turtle.left(90)
        turtle.forward(self.size*(1-reduction_ratio)/2)
        turtle.right(90)
        self.location[0] = turtle.pos()[0]
        self.location[1] = turtle.pos()[1]

        # adjust the size according to the reduction ratio
        self.size *= reduction_ratio

    def draw(self):
        self.__set_property()
        self.draw_polygon()

        for _ in range(self.inside_repeat):
            self.set_position(0.618)
            self.draw_polygon()

class Painter():
    def __init__(self,amount=30,side=3,randomized=False,inside_draw=0):
        self.amount = amount
        self.side = side
        self.randomized = randomized
        self.inside_draw = inside_draw
    
    def draw(self,amount=20,side=[3],randomized=False,inside_draw=0):
        for _ in range(amount):
            if randomized == True:
                inside_draw = random.randint(0,4)
            shape_size = random.choice(side)
            new_shape = Shape(num_sides=shape_size, inside_repeat=inside_draw)
            new_shape.draw()

    def get_user_input(self):
        index = input("Which art do you want to generate? Enter a number between 1 to 9 inclusive: ")
        if index == "1":
            self.draw()
        elif index == "2":
            self.draw(side=[4])
        elif index == "3":
            self.draw(side=[5])
        elif index == "4":
            self.draw(side=[3,4,5])
        elif index == "5":
            self.draw(side=[3],inside_draw=3)
        elif index == "6":
            self.draw(side=[4],inside_draw=3)
        elif index == "7":
            self.draw(side=[5], inside_draw=3)
        elif index == "8":
            self.draw(side=[3,4,5], inside_draw=3)
        elif index == "9":
            self.draw(side=[3,4,5], randomized=True)
        else:
            print("Please input valid choice")

turtle.speed(0)
turtle.bgcolor('black')
turtle.tracer(0)
turtle.colormode(255)

pikatchu = Painter()
pikatchu.get_user_input()
# hold the window; close it by clicking the window close 'x' mark
turtle.done()