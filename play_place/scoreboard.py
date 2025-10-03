

"""
This module defines the `Scoreboard` class, which manages the display of player-related
information such as name, rank, trophies, and game state in the Crossy Spinny game.

Classes:
    - Scoreboard: Handles the visual representation of player details and game progress.

Dependencies:
    - turtle: Used for drawing the scoreboard on the game screen.
"""

from turtle import Turtle
FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.color('black')
        self.level = 1
        self.goto(-360,360)
        self.pause = False
        self.player_rank = None
        self.player_trophies = None

    def write_crosses(self):
            self.clear()
            self.goto(-360,360)
            self.write(f'Player: {self.player_name}', font=FONT)
            self.goto(-360,330)
            self.write(f'Crosses: {self.player_crosses}', font=FONT)




    def write_player_name(self):
        self.goto(-360,360)
        self.write(f'Player: {self.player_name}', font=FONT)



    def write_player_rank(self):
        self.goto(-360,330)
        self.write(f'Rank: {self.player_rank}', font=FONT)

    def write_trophies(self):
        self.goto(-360,300)
        self.write(f'Trophies: {self.player_trophies}', font=FONT)

    def update_palyer_details(self):
        self.clear()
        self.write_player_name()
        self.write_player_rank()
        self.write_trophies()

    def inc_trophies(self):
        self.player_trophies += 1
        self.update_palyer_details()

    def update_rank(self):
        p_t = self.player_trophies

        if 0 <= p_t <= 1:
            self.player_rank = 'Bronze 🥉'
        elif 2 <= p_t <= 3:
            self.player_rank = 'Silver 🥈'
        elif p_t > 3:
            self.player_rank = 'Gold 🏅'


    def write_player_details(self, player_name, player_rank, player_trophies,player_practice_details ):
        if self.mode == 'competitive':

            self.player_name = player_name
            self.write_player_name()

            self.player_rank = player_rank
            self.write_player_rank()

            self.player_trophies = player_trophies
            self.write_trophies()
            self.player_prac_det = player_practice_details
            self.player_crosses = player_practice_details['Crosses']
        elif self.mode == 'practice':
            self.player_crosses = player_practice_details['Crosses']
            self.player_name = player_name
            self.player_prac_det = player_practice_details
            self.write_crosses()



    def inc_crosses(self):
        self.player_crosses += 1
        self.write_crosses()

    def game_over(self):
        self.goto(0,0)
        self.write('Game Over',align='center' ,font=FONT)
    def set_pause(self):
        if self.pause == False:
            self.goto(0,0)
            self.write('Pause',align='center' ,font=FONT)
        elif self.pause:
            self.goto(-360,360)
            self.clear()
            self.write_player_details(player_name = self.player_name, player_rank = self.player_rank, player_trophies=self.player_trophies, player_practice_details=self.player_prac_det )

        self.pause = not self.pause



