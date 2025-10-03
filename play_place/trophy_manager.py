
from turtle import Turtle
import random

FONT = ("Courier", 24, "normal")

class TrophyManager:
    """
    A class to manage the creation, tracking, and resetting of trophies in the simulation.

    Attributes:
        all_trophies (list): A list that stores all created trophy objects.

    Methods:
        __init__(self): Initializes the TrophyManager by creating two trophies at random positions.
        create_trophy(self): Creates a new trophy at a random position and adds it to the list of trophies.
        reset(self): Resets all trophies by clearing them and reinitializing the TrophyManager.
        check_t1(self, player, score_board): Checks if the player has collected the first trophy. If collected, it updates the score.
        check_t2(self, player, score_board): Checks if the player has collected the second trophy. If collected, it updates the score.
    """
    def __init__(self):
        self.all_trophies = []
        self.create_trophy()
        self.create_trophy()
    def create_trophy(self):
        new_trophy_turt = Turtle()

        ran_x = random.randint(-280,280)
        ran_y = random.randint(-280,280)

        new_trophy_turt.hideturtle()
        new_trophy_turt.penup()

        new_trophy_turt.goto(ran_x,ran_y)

        new_trophy_turt.write('🏆', font=FONT)


        self.all_trophies.append(new_trophy_turt)
    def reset(self):
        for trophy in self.all_trophies:
            if not isinstance(trophy,NoneTrophy):
                trophy.clear()
        self.__init__()


    def check_t1(self,player,score_board):
        if self.all_trophies[0].distance(player) < 30:
            self.all_trophies[0].clear()
            self.all_trophies[0] = NoneTrophy()
            score_board.inc_trophies()
    def check_t2(self,player,score_board):
        if self.all_trophies[1].distance(player) < 30:
            self.all_trophies[1].clear()
            self.all_trophies[1] = NoneTrophy()
            score_board.inc_trophies()



class NoneTrophy:
    """
    A placeholder class used to represent a "non-trophy" state, allowing for empty trophy slots.

    Methods:
        __init__(self): Initializes the NoneTrophy with no specific attributes.
        distance(self, player): Returns a fixed distance value (40), used to check the player’s interaction with a non-trophy.
    """

    def __init__(self):
        pass
    def distance(self,player):
        return 40











