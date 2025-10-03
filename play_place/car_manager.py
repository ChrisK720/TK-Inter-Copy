from turtle import Turtle

import random
import time
COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
DIRECTIONS = [180,270,360,90]

MOVE_INCREMENT = 10


class CarManager:
    """
    A class to manage the creation and movement of cars in a simulation.

    Attributes:
        all_cars (list): A list that stores all car objects created.
        dir_ind (int): The index used to determine the direction of the cars.
        dir (int): The current direction in which the cars will move (one of 180, 270, 360, 90).

    Methods:
        __init__(self): Initializes the CarManager with an empty car list and sets the initial direction.
        create_car(self): Creates a new car with a random color and places it at a random position
                          based on the current direction. The car is added to the all_cars list.
        set_dir(self, new=False, from_save=False, from_save_dir_ind=None):
            Updates the direction of the cars. If `new` is True, it cycles through the available directions.
            If `from_save` is True, it sets the direction from a saved state using `from_save_dir_ind`.
    """

    def __init__(self):
        self.all_cars = []
        self.dir_ind = 0
        self.set_dir()



    def create_car(self):


        new_car = Turtle('square')
        new_car.shapesize(stretch_wid=1, stretch_len=2)
        new_car.penup()
        new_car.color(random.choice(COLORS))
        if self.dir == 180:
            random_cor_val = random.randint(-250,251)
            new_car.goto(300, random_cor_val)
        elif self.dir == 270:
            random_cor_val = random.randint(-250,251)
            new_car.goto(random_cor_val, 300)
        elif self.dir == 360:
            random_cor_val = random.randint(-250,251)
            new_car.goto(-300, random_cor_val)
        elif self.dir == 90:
            random_cor_val = random.randint(-250,251)
            new_car.goto(random_cor_val, -300)


        new_car.seth(self.dir)
        self.all_cars.append(new_car)




    def set_dir(self, new=False, from_save=False, from_save_dir_ind=None):

        for car in self.all_cars:
            car.hideturtle()
        self.all_cars = []
        if new:
            if self.dir_ind == len(DIRECTIONS) - 1:
                self.dir_ind = 0
            elif self.dir_ind < len(DIRECTIONS) - 1:
                self.dir_ind += 1


        elif from_save:
            self.dir_ind = from_save_dir_ind
        self.dir = DIRECTIONS[self.dir_ind]










