

"""
This module contains all the logic responseible for a players gameplay, from knowing who
they are to authorising them to setting up the gaming screen and listening and responding
to all their interactions.




Functions:
    - play_as: Sets up the play as page where somone can see the list all of all the players
      who have signed up.
    - authorise: gives the user the chance to enter in their password.Thy must get this right
                 to start playing as that specific player
    - run game: starts the game, so sets up the screen score board, cars and everything need for the user to
    play

    - record_player_det_comp:  Records a competive players details to the data.json.

    - record_player_det_prac: Records a practice players details to the data.json.

    - pre_menu: gives user the chance to get back to the home page or get back to the or go to the leaderboard
      when the game ends

    - leader_board: Transitions the application to the leaderboard interface, destroys the
      main UI, and initializes the leaderboard manager. Re-initializes or transitions to
      the boss screen depending on the leaderboard manager's state.

    - boss_up: Transitions the application to the boss mode, destroying the current UI
      if triggered from the home screen. Initializes the boss manager and re-initializes
      the main UI if the boss manager is closed.


"""











import tkinter as tk
from tkinter import PhotoImage, simpledialog, messagebox, Button
import time
import random

from turtle import Screen, Turtle
import turtle
from play_place.player import Player
from play_place.car_manager import CarManager
from play_place.scoreboard import Scoreboard
from play_place.trophy_manager import TrophyManager
import json
import sys



bg_img_name = 'tortoise_good_dim.png'
image_path = '/'.join([sys.path[0],bg_img_name])

COLUMN_LIST=[(0,1,2,3),(4,5,6,7),(8,9,10,11)]
STARTING_MOVE_DISTANCE = 1
FONT_BIG = ("Arial", 20, "bold")
FONT_SMALL = ("Arial", 14)













class PlayManager:
    def __init__(self):
        self.play_window = tk.Tk()
        self.close = False
        turtle.TurtleScreen._RUNNING=True
        self.play_window.bind("b", lambda event: self.boss_up_from_main())
        self.save = False
        self.player_name = ''
        self.t_counts = 0
        self.c_counts = 0
        self.player_shield = False
        self.boss = False
        self.le_bo_open = False

        self.trophy_touched = False
        self.not_yet_menu = True
        self.game_end = False


        self.mode = '' # This is given its value when the play method of the Home instance is called


    def close_window(self):
        self.play_window.destroy()

    def boss_up_from_main(self):
        self.close_window()
        self.close = True
        self.boss = True

    def back_to_menu_from_main(self):
        self.close = True
        self.close_window()

    def boss_up(self):

        self.close = True
        self.boss = True
        self.not_yet_menu = False

    def back_to_menu(self):

        time.sleep(1.5)
        self.close = True







    def play_as(self):



        self.play_window.title("Play Page")
        self.bg_img = PhotoImage(file=image_path)

        self.play_window.geometry(f"{self.bg_img.width()}x{self.bg_img.height()}")
        background_label = tk.Label(self.play_window, image=self.bg_img)
        background_label.place(x=0, y=0, relwidth=1, relheight=1)
        heading = tk.Label(self.play_window, text="Players", font=FONT_BIG, fg="white")
        heading.place(x=270, y=50)

        self.back_to_menu_btn = Button(text='Back', width=12, command=self.back_to_menu_from_main)
        self.back_to_menu_btn.place(x=20,y=20)

        # Below is the section where you handle the column display of the players.
        with open('data.json','r') as json_file:
            data = json.load(json_file)
            player_names = list(data.keys()) # Get all the names of the players form the data.json file
        for index,player in enumerate(player_names):

            # A row contains 4 players list downwards

            if index in COLUMN_LIST[0]:
                # If the index of the player is in the first tuple of COLUMN_LIST then we know that this player
                # must appear in the first row.
                column_num = 1
                btn_x_cor = 80 # players of the same column must have the same x coordinate
                y_offset_factor = (index + 1) % len(COLUMN_LIST[column_num-1]) # the next player must be placed a little
                # lower than the one below it
                # y_offset factor is the interger that is multiplied by 100 do get the player's y coordinate
                # since y off set goes from 1 to 4 then we effectively place the buttons of this column at 100,200,300,400
                # respectively
                if y_offset_factor == 0:
                    y_offset_factor = 4
                btn_y_cor = 100 * y_offset_factor

            elif index in COLUMN_LIST[1]:
                column_num = 2 # same logic as explained above
                btn_x_cor = 80 + (175 * 1)
                y_offset_factor = (index + 1) % len(COLUMN_LIST[column_num-1])
                if y_offset_factor == 0:
                    y_offset_factor = 4
                btn_y_cor = 100 * y_offset_factor

            elif index in COLUMN_LIST[2]:
                column_num = 3 # same logic as explained above
                btn_x_cor = 80 + (175 * 2)
                y_offset_factor = (index + 1) % len(COLUMN_LIST[column_num-1])
                if y_offset_factor == 0:
                    y_offset_factor = 4
                btn_y_cor = 100 * y_offset_factor


            player_details_list = ['Email','Password','Rank','Trophies','PracticeDetails','Settings','Password']
            player_details_dict = {player_detail:data[player][player_detail] for player_detail in player_details_list}
            player_details_dict['Name'] = player
            player_details_dict['Mode'] = self.mode









            player_button = tk.Button(self.play_window, text=player, command= lambda player_details_dict=player_details_dict: self.authorise(player_details_dict=player_details_dict), font=FONT_SMALL, width=10, height=2)
            player_button.place(x=btn_x_cor, y=btn_y_cor)
        self.play_window.mainloop()

    def record_player_det_comp(self):


        with open('data.json','r') as data_file:

            data = json.load(data_file)

            # Make a copy of the players details as a dictionary
            player_dict_to_update = data[self.player_details_dict['Name']]


            # Make get all the new_players details from the self.score_board
            player_new_rank = self.score_board.player_rank
            player_new_trophies = self.score_board.player_trophies



            # Update our copy of the player details with the new values
            player_dict_to_update['Rank'] = player_new_rank
            player_dict_to_update['Trophies'] = player_new_trophies


            new_data = {self.player_details_dict['Name']: player_dict_to_update}
            data.update(new_data)

            with open('data.json','w') as data_file:
                data.update(new_data)
                json.dump(data, data_file,indent=4)

    def record_player_det_prac(self):


        with open('data.json','r') as data_file:

            data = json.load(data_file)

            # Make a copy of the players details as a dictionary
            player_dict_to_update = data[self.player_details_dict['Name']]


            # # Make get all the new_players details from the self.score_board

            player_new_crosses = self.score_board.player_crosses


            # Update our copy of the player details with the new values

            player_dict_to_update['PracticeDetails']['Crosses'] = player_new_crosses

            new_data = {self.player_details_dict['Name']: player_dict_to_update}
            data.update(new_data)

            with open('data.json','w') as data_file:
                data.update(new_data)
                json.dump(data, data_file,indent=4)

    def authorise(self,player_details_dict):
    # Prompt the user for a password
        users_inp = simpledialog.askstring(f"{player_details_dict['Name']}'s Password", "Password:", show="*")
        if users_inp == player_details_dict['Password']:
            self.run_game(player_details_dict=player_details_dict)
        else:
            messagebox.showinfo(title='Oops', message="Wrong Passowrd")



    def run_game(self, player_details_dict):
        global player_manager_tracker
        # Make self.score_board have the mode that is in tn the self.player_details_dict then in the self.score_board methods
        # you need to make each method perform according to the mode if mode is competitive then the write_deatlls
        # in self.score_board should do what it_is already doing otherwise it should write the players crosses
        # Next you need to add trophies to collect and snakes to avoid and make the motion of the trurtle be
        # forwards, backwards, left and right
        self.player_details_dict = player_details_dict
        self.screen = Screen()
        self.screen.setup(width=800, height=800)





        self.close_window()

        self.player = Player()
        self.car_manager = CarManager()
        self.player_key = player_details_dict['Name'] + '_' + player_details_dict['Mode']
        self.player_up_key = player_details_dict['Settings']['UpKey']
        self.player_down_key = player_details_dict['Settings']['DownKey']
        self.player_right_key = player_details_dict['Settings']['RightKey']
        self.player_left_key = player_details_dict['Settings']['LeftKey']

        prev_pm = player_manager_tracker.all_player_managers.get(self.player_key)

        if prev_pm:
            self.player.dir_ind = prev_pm.player.dir_ind
            self.player.set_dir(from_save=True, from_save_dir=prev_pm.player.dir)

            self.car_manager.set_dir(from_save=True, from_save_dir_ind=prev_pm.car_manager.dir_ind)

        else:
            self.player.set_dir()



        self.score_board = Scoreboard()
        self.score_board.mode = self.player_details_dict['Mode']





        if self.player_details_dict['Mode'] == 'competitive':

            self.trophy_manager = TrophyManager()
            self.mode = 'competitive'

        self.screen.setup(width=800, height=800)
        self.screen.tracer(0)

        self.screen.listen()
        self.enable_keys()
        self.screen.onkey(self.boss_up,'b')
        self.screen.ontimer(self.clear_counts,100)

        self.screen.onclick(self.check_btns_clicked)

        game_speed = 0.005
        game_is_on = True

        # Quit Button set_up
        self.screen.addshape('quit_btn_spiny.gif')
        self.screen.addshape('save_and_quit_btn_crossy_spiny.gif')
        self.screen.addshape('LeaderBoardCrossySpiny.gif')

        self.score_board.write_player_details(player_name = self.player_details_dict['Name'], player_rank=self.player_details_dict['Rank'],player_trophies=self.player_details_dict['Trophies'],player_practice_details=self.player_details_dict['PracticeDetails'])
        self.quit_button = Turtle()
        self.quit_button.penup()
        self.quit_button.hideturtle()
        self.quit_button.goto(0, 320)
        self.quit_button.shape('quit_btn_spiny.gif')

        self.save_button = Turtle()
        self.save_button.penup()
        self.save_button.hideturtle()
        self.save_button.goto(0,260)
        self.save_button.shape('save_and_quit_btn_crossy_spiny.gif')

        self.le_bo_btn = Turtle()
        self.le_bo_btn.penup()
        self.le_bo_btn.hideturtle()
        self.le_bo_btn.goto(0,200)
        self.le_bo_btn.shape('LeaderBoardCrossySpiny.gif')





        while True:
            if not game_is_on and self.mode == 'practice':
                self.record_player_det_prac()
                break
            if not game_is_on and self.mode == 'competitive':
                self.score_board.update_rank()
                self.record_player_det_comp()
                break
            if self.close:
                if self.mode == 'competitive':
                    self.score_board.update_rank()
                    self.record_player_det_comp()
                elif self.mode == 'practice':
                    self.record_player_det_prac()
                self.screen.bye()
                break

            if self.score_board.pause:
                self.screen.update()
                self.show_quit_btn()
                self.show_save_btn()
                self.show_le_bo_btn()
                self.disable_keys()

                if self.close:
                    if self.mode == 'competitive':
                        self.record_player_det_comp()
                    elif self.mode == 'practice':
                        self.record_player_det_prac()



                    self.screen.bye()
                    break




                continue
            else:
                self.hide_quit_btn()
                self.hide_save_btn()
                self.hide_le_bo_btn()
                self.enable_keys()

            # Here we check if the players y-cordinate is greater than 280 if it is then they have reached the end so we place them
            # back at the center and increase the level as well as increase the speed
            if self.player.dir_checker_dict[str(self.player.dir)]():
                self.player.set_dir(new=True)


                self.car_manager.set_dir(new=True)
                if game_speed > 0.001:
                    game_speed *= 0.9

                if self.mode == 'practice':
                    self.score_board.inc_crosses()
                else:
                    self.trophy_manager.reset()





            num = random.randint(0,50)

            if num == 1:
                self.car_manager.create_car()
            if self.mode == 'practice':
                for car in self.car_manager.all_cars:

                    if car.distance(self.player) < 22 and not self.player_shield:

                        self.score_board.game_over()
                        self.screen.update()
                        self.pre_menu()
                    car.fd(STARTING_MOVE_DISTANCE)

             # If the player has touched a trophy and moved away from we set
            # self.touched_trophy = False otherwise it remaains as true so that we do not add to more than
            # one trophy at a time
            if self.mode == 'competitive':
                self.trophy_manager.check_t1(player=self.player,score_board=self.score_board)
                self.trophy_manager.check_t2(player=self.player,score_board=self.score_board)
                for car in self.car_manager.all_cars:

                    if car.distance(self.player) < 22 and not self.player_shield:
                        self.score_board.update_rank()
                        self.score_board.game_over()
                        self.screen.update()
                        self.pre_menu()
                    car.fd(STARTING_MOVE_DISTANCE)












            time.sleep(game_speed)

            self.screen.update()


        self.screen.mainloop()

    def pre_menu(self):

        self.disable_keys()
        while self.not_yet_menu:
            self.show_quit_btn()
            self.show_le_bo_btn(x=0,y=260)
            self.game_end = True
            self.screen.update()

    def disable_keys(self):
        """
    Disables all key bindings for the game.

    This method removes key event listeners for player movement and other
    game-specific controls (e.g., pause, shield activation).
    """
        self.screen.onkey(None,self.player_up_key)
        self.screen.onkey(None,self.player_down_key)
        self.screen.onkey(None,self.player_right_key)
        self.screen.onkey(None,self.player_left_key)
        if not self.score_board.pause:
            self.screen.onkey(None,'p')
        self.screen.onkey(None,'t')
        self.screen.onkey(None,'c')

    def enable_keys(self):
        """
    Enables key bindings for the game.

    Reassigns key event listeners for player movement and other
    game-specific controls (e.g., pause, shield activation).
    """
        self.screen.onkey(self.player.move_up,self.player_up_key)
        self.screen.onkey(self.player.move_down,self.player_down_key)
        self.screen.onkey(self.player.move_right,self.player_right_key)
        self.screen.onkey(self.player.move_left,self.player_left_key)
        self.screen.onkey(self.score_board.set_pause,'p')
        self.screen.onkey(self.count_t,'t')
        self.screen.onkey(self.count_c,'c')






    def show_quit_btn(self):
        """
    Displays the quit button on the screen.
    """
        self.quit_button.showturtle()

    def hide_quit_btn(self):
        """
    Hides the quit button from the screen.
    """
        self.quit_button.hideturtle()


    def show_save_btn(self):
        """
    Displays the save button on the screen.
    """
        self.save_button.showturtle()

    def hide_save_btn(self):
        """
    Hides the save button from the screen.
    """
        self.save_button.hideturtle()

    def show_le_bo_btn(self, x=None, y=None):
        """
    Displays the leaderboard button on the screen.

    Optionally repositions the button before showing it.

    Args:
        x (int): Optional. The x-coordinate for positioning the button.
        y (int): Optional. The y-coordinate for positioning the button.
    """
        if x == 0 and y:
            self.le_bo_btn.goto(x=x,y=y)
        self.le_bo_btn.showturtle()

    def hide_le_bo_btn(self):
        """
    Hides the leaderboard button from the screen.
    """
        self.le_bo_btn.hideturtle()

    def count_t(self):
        """
    Increments the `t` count, used for special abilities or game actions.
    """
        self.t_counts += 1

    def count_c(self):
        """
    Increments the `c` count, used for special abilities or game actions.
    """
        self.c_counts += 1


    def clear_counts(self):
        """
    Clears the counters (`t_counts` and `c_counts`) and triggers special abilities.

    Abilities:
        - Activates a shield if `c_counts` is 2 and `t_counts` is 1.
        - Doubles the player's speed if `t_counts` is 2 and `c_counts` is 1.

    Resets counters to zero and schedules itself to run every 4 seconds.
    """
        if self.c_counts == 2 and self.t_counts == 1:
            self.give_player_shield()
            self.screen.ontimer(self.remove_shield, 10000)

        elif self.t_counts == 2 and self.c_counts == 1:
            self.double_player_speed()
            self.screen.ontimer(self.set_back_speed, 10000)

        self.t_counts = 0
        self.c_counts = 0
        self.screen.ontimer(self.clear_counts,4000)

    def double_player_speed(self):
        """
    Doubles the player's movement speed.
    """
        self.player.move_speed = 20

    def give_player_shield(self):
        """
    Grants the player a temporary shield for protection.
    """
        self.player_shield = True

    def remove_shield(self):
        """
    Removes the player's shield after its duration expires.
    """
        self.player_shield = False

    def set_back_speed(self):
        """
    Resets the player's movement speed to its original value.
    """
        self.player.move_speed = 10









    def check_quit_clicked(self, client_x, client_y):
        """
    Checks if the quit button is clicked based on the client's mouse position.

    Args:
        client_x (int): The x-coordinate of the client's mouse click.
        client_y (int): The y-coordinate of the client's mouse click.

    If clicked, marks the game as closed and removes the player manager from the tracker.
    """
        quit_x = self.quit_button.xcor()
        quit_y = self.quit_button.ycor()

        quit_x_lb = quit_x - 70
        quit_x_ub = quit_x + 70

        quit_y_lb = quit_y - 30
        quit_y_ub = quit_y + 30

        if client_x > quit_x_lb and client_x < quit_x_ub and client_y > quit_y_lb and client_y < quit_y_ub:
            self.close = True
            self.not_yet_menu = False
            del player_manager_tracker.all_player_managers[self.player_key]

    def check_save_clicked(self, client_x, client_y):
        """
    Checks if the save button is clicked based on the client's mouse position.

    Args:
        client_x (int): The x-coordinate of the client's mouse click.
        client_y (int): The y-coordinate of the client's mouse click.

    If clicked, saves the player's current state and records it in the player manager tracker.
    """
        save_x = self.save_button.xcor()
        save_y = self.save_button.ycor()

        save_x_lb = save_x - 70
        save_x_ub = save_x + 70

        save_y_lb = save_y - 30
        save_y_ub = save_y + 30

        if client_x > save_x_lb and client_x < save_x_ub and client_y > save_y_lb and client_y < save_y_ub:
            self.close = True

            player_manager_tracker.record_pm(player_manager=self,player_name=self.player_details_dict['Name'], player_mode=self.player_details_dict['Mode'])
            self.player_dir = self.player.dir
            self.player_dir_ind = self.player.dir_ind
            self.player_name = self.player_details_dict['Name']

    def check_le_bo_clicked(self, client_x, client_y):
        """
    Checks if the leaderboard button is clicked based on the client's mouse position.

    Args:
        client_x (int): The x-coordinate of the client's mouse click.
        client_y (int): The y-coordinate of the client's mouse click.

    If clicked, opens the leaderboard page.
    """
        le_bo_x = self.le_bo_btn.xcor()
        le_bo_y = self.le_bo_btn.ycor()

        le_bo_x_lb = le_bo_x - 70
        le_bo_x_ub = le_bo_x + 70

        le_bo_y_lb = le_bo_y - 30
        le_bo_y_ub = le_bo_y + 30

        if client_x > le_bo_x_lb and client_x < le_bo_x_ub and client_y > le_bo_y_lb and client_y < le_bo_y_ub:
            self.close = True
            self.le_bo_open = True
            self.not_yet_menu = False


    def check_btns_clicked(self, client_x, client_y,game_end=False):
        """
    Checks if any of the main buttons (quit, save, leaderboard) are clicked.

    Args:
        client_x (int): The x-coordinate of the client's mouse click.
        client_y (int): The y-coordinate of the client's mouse click.
        game_end (bool): Whether the game has ended. Defaults to False.

    Handles button-specific logic, such as saving or quitting the game.
    """
        game_end = self.game_end
        self.check_quit_clicked(client_x=client_x, client_y=client_y)
        if not game_end:
            self.check_save_clicked(client_x=client_x, client_y=client_y)

        self.check_le_bo_clicked(client_x=client_x, client_y=client_y)



class PlayerManagerTracker():
    """
    A class to track and manage player instances during gameplay.

    This class maintains a dictionary of all active player managers
    and provides methods to record new player managers and associate
    them with a unique key.

    Attributes:
        all_player_managers (dict): A dictionary that stores all active player managers
                                    using a unique key derived from the player's name and mode.
    """

    def __init__(self):
        self.all_player_managers = dict()


    def record_pm(self, player_manager, player_name,player_mode):
        player_key = player_name + '_' + player_mode
        self.all_player_managers[player_key] = player_manager

player_manager_tracker = PlayerManagerTracker()





