"""
This module contains all the logic that determines what page is rendered and what point
and how the pages connte with each other. The pages can be thought of as methods that the Home class
below has.

Class:
    - Home: Main game class responsible for setting up the UI and handling events.


Functions:
    - The init method sets up the home page of the game.
    - play: Opens the play page that is used to handle who is playing and
    whether they are allowed to play as that user.
    - update_score: Updates the player's score.

    - sign_up: Transitions the application to the sign-up interface, destroys the main UI,
      and initializes the sign-up manager. Re-initializes or transitions to the boss screen
      depending on the sign-up manager's state.

    - settings: Transitions the application to the settings interface, destroys the main UI,
      and initializes the settings manager. Re-initializes or transitions to the boss screen
      depending on the settings manager's state.

    - specials: Transitions the application to the specials interface, destroys the main UI,
      and initializes the specials manager. Re-initializes or transitions to the boss screen
      depending on the specials manager's state.

    - leader_board: Transitions the application to the leaderboard interface, destroys the
      main UI, and initializes the leaderboard manager. Re-initializes or transitions to
      the boss screen depending on the leaderboard manager's state.

    - boss_up: Transitions the application to the boss mode, destroying the current UI
      if triggered from the home screen. Initializes the boss manager and re-initializes
      the main UI if the boss manager is closed.

Dependencies:
    - tkinter: Used for the graphical user interface.
    - random: Used for generating random game events.
"""

import tkinter as tk
from tkinter import messagebox
from tkinter import PhotoImage
from play_place.play_manger import PlayManager
from sign_up_place.sign_up_manager import SignUpManager
from settings_place.settings_manager import SettingsManager
from specials_place.specials_manager import SpecialsManager
from boss_place.boss_manager import BossManager
from leader_board_place.leader_board_manager import LeaderBoardManager







# Load the background image
BG_IMG_FILE_PATH = 'tortoise_good_dim.png'
# Constants used in main.py are defined here
STARTING_MOVE_DISTANCE = 1


FONT = ("Arial", 14)


class Home:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Crossy Spinny")
        bg_img = PhotoImage(file=BG_IMG_FILE_PATH)

        self.competitive = tk.IntVar()
        self.practice = tk.IntVar()


        self.competitive.set(0)
        self.practice.set(0)
        self.all_play_managers = []
        self.use_new_play_manager = False
        self.root.bind("b", lambda event: self.boss_up(from_home=True))



        # Set window size to match the background image
        self.root.geometry(f"{bg_img.width()}x{bg_img.height()}")

        # Set the background image
        background_label = tk.Label(self.root, image=bg_img)
        background_label.place(x=0, y=0, relwidth=1, relheight=1)

        # Create and place the buttons on the screen
        play_as_button = tk.Button(
    self.root,
    text="Play as",
    command=self.play,
    font=FONT,
    width=10,
    height=2
)
        play_as_button.place(x=250, y=50)

        signup_button = tk.Button(
    self.root,
    text="Sign Up",
    command=self.sign_up,
    font=FONT,
    width=10,
    height=2
)
        signup_button.place(x=250, y=100)

        leader_board_button = tk.Button(
    self.root,
    text="Leader Board",
    command=self.leader_board,
    font=FONT,
    width=10,
    height=2
)
        leader_board_button.place(x=250, y=150)

        settings_button = tk.Button(
    self.root,
    text="Settings",
    command=self.settings,
    font=FONT,
    width=10,
    height=2
)
        settings_button.place(x=250, y=200)

        specials_button = tk.Button(
    self.root,
    text="Specials",
    command=self.specials,
    font=FONT,
    width=10,
    height=2
)
        specials_button.place(x=250, y=250)

        competitive_tick_btn = tk.Checkbutton(
    self.root,
    text='Competitive',
    variable=self.competitive
)
        competitive_tick_btn.place(x=250,y=300)

        practice_tick_btn = tk.Checkbutton(
    self.root,
    text='Practice',
    variable=self.practice
)
        practice_tick_btn.place(x=250,y=350)

        # Run the application
        self.root.mainloop()





    def play(self):
        count = 0
        mode = None
        error = False

        if self.competitive.get():
            mode = 'competitive'
            count += 1
        if self.practice.get():
            count += 1
            mode = 'practice'
        if count == 2:
            error = True
            messagebox.showinfo(title='Oops', message="You can only check one difficulty box")

        elif not mode:
            error = True
            messagebox.showinfo(title='Oops', message="Please Choose a difficulty")


        if not error:

            self.root.destroy()
            self.root = None
            self.play_manager = PlayManager()
            self.play_manager.mode = mode
            self.play_manager.play_as()

            if self.play_manager.close and not self.play_manager.boss:
                if self.play_manager.le_bo_open:
                    self.leader_board()
                else:
                    self.__init__()
            elif self.play_manager.close and self.play_manager.boss:
                self.boss_up()



    def sign_up(self):
        if self.root:
            self.root.destroy()
            self.root = 0
        self.sign_up_manager = SignUpManager()
        if self.sign_up_manager.close and not self.sign_up_manager.boss:
            self.__init__()
        elif self.sign_up_manager.close and self.sign_up_manager.boss:
            self.boss_up()


    def settings(self):
        if self.root:
            self.root.destroy()
            self.root = 0
        self.settings_manager = SettingsManager()
        if self.settings_manager.close and not self.settings_manager.boss:
            self.__init__()
        elif self.settings_manager.close and self.settings_manager.boss:
            self.boss_up()

    def specials(self):
        if self.root:
            self.root.destroy()
            self.root = 0
        self.specials_manager = SpecialsManager()
        if self.specials_manager.close and not self.specials_manager.boss:
            self.__init__()
        elif self.specials_manager.close and self.specials_manager.boss:
            self.boss_up()
    def leader_board(self):
        if self.root:
            self.root.destroy()
            self.root = 0
        self.leader_board_manager = LeaderBoardManager()
        if self.leader_board_manager.close and not self.leader_board_manager.boss:
            self.__init__()
        elif self.leader_board_manager.close and self.leader_board_manager.boss:
            self.boss_up()



    def boss_up(self,from_home=False):
        if from_home:
            self.root.destroy()
        self.boss_manager = BossManager()
        if self.boss_manager.close:
            self.__init__()

home = Home()
