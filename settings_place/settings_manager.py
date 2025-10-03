from tkinter import *
from tkinter import messagebox
import json




class SettingsManager:
    """
    A class to manage the settings of the player, allowing the user to configure control keys and save them.

    Attributes:
        window (Tk): The tkinter window used to display the settings interface.
        entries_to_clear (list): A list of entry widgets to be cleared when necessary.
        close (bool): A flag indicating whether the window has been closed.
        boss (bool): A flag indicating whether the boss mode is active.
        valid_keys (list): A list of valid keys that can be used for configuration.
        authorised (bool): A flag indicating whether the player is authorized after input validation.

    Methods:
        __init__(self): Initializes the settings window, sets up UI elements, and binds actions.
        check_authorise(self): Continuously checks and validates player credentials to authorize access.
        authorise(self, submiting=False): Validates the player's credentials from a JSON file.
        clear_entries(self): Clears all user inputs from the entry fields.
        write_info(self): Saves the updated control key settings into the JSON file and closes the window.
        close_self(self): Closes the settings window.
        boss_up(self): Activates boss mode and closes the settings window.
        make_valid_keys(self): Defines a list of valid keys that can be used in key configuration.
        keys_valid(self): Checks if all key entries are valid based on the predefined valid keys.
    """
    def __init__(self):
        self.window = Tk()
        self.window.title('Settings')
        self.window.bind("b", lambda event: self.boss_up())
        self.window.config(padx=20, pady=20, bg='white')
        self.window.geometry("625x502")
        self.entries_to_clear = []
        self.close = False
        self.boss = False
        self.make_valid_keys()

        self.canvas = Canvas(width=625,height=502,bg='white',highlightthickness=0)
        self.canvas.grid(row=0,column = 0, columnspan=12, rowspan=12)

        self.back_to_menu_btn = Button(text='Back', width=12, command=self.close_self)
        self.back_to_menu_btn.place(x=400,y=0)

        #Guidelines
        self.guide_line_label = Label(self.window, text="Forbiden Keys: C,P,T,B", font=("Arial", 18,"bold"), fg="blue", bg='White')
        self.guide_line_label.grid(row=1, column=0, columnspan=2, padx=0, sticky="w")

        #player_name
        self.player_name_label = Label(text='Player name')
        self.player_name_label.grid(row=2,column=0)

        self.player_name_inp = Entry(width=35)
        self.player_name_inp.grid(row=2,column=1, columnspan=2)


        #player_password
        self.player_password_label = Label(text='Password')
        self.player_password_label.grid(row=3,column=0)

        self.player_password_inp = Entry(width=35)
        self.player_password_inp.grid(row=3,column=1, columnspan=2)




        #Up key label and input widget
        self.up_key_label = Label(text='Up Key')
        self.up_key_label.grid(row=4,column=0)

        self.up_key_inp = Entry(width=35)
        self.up_key_inp.grid(row=4,column=1, columnspan=2)
        self.entries_to_clear.append(self.up_key_inp)


        #Down key label and input widget:
        self.down_key_label = Label(text='Down Key')
        self.down_key_label.grid(row=5, column=0)
        self.down_key_inp = Entry(width=35)
        self.down_key_inp.grid(row=5,column=1,columnspan=2)
        self.entries_to_clear.append(self.down_key_inp)



        # Right Key label and input widget:
        self.right_key_label = Label(text='Right Key')
        self.right_key_label.grid(row=6,column=0)
        self.right_key_inp = Entry(width=22)
        self.right_key_inp.grid(row=6,column=1)
        self.entries_to_clear.append(self.right_key_inp)


        self.left_key_label = Label(text='Left Key')
        self.left_key_label.grid(row=7,column=0)
        self.left_key_inp = Entry(width=22)
        self.left_key_inp.grid(row=7,column=1)
        self.entries_to_clear.append(self.left_key_inp)



        # Add btn
        self.add_btn = Button(text='Submit', width=36, command=self.write_info)
        self.add_btn.grid(row=8,column=1, columnspan=2)


        self.window.after(300,self.check_authorise)




        self.window.mainloop()



    def check_authorise(self):
        self.authorise()

        if self.authorised:
            return True
        self.clear_entries()
        self.window.after(300, self.check_authorise)


    def authorise(self, submiting= False):
        player_name = self.player_name_inp.get()
        player_password = self.player_password_inp.get()

        with open('data.json','r') as data_file:
            data = json.load(data_file)

            player_details = data.get(player_name)
            if not player_details:
                self.authorised = False
                return 0 # This just so that it does not go on to evaluate the follwing if
            real_password = player_details['Password']
            if player_password == real_password:
                print('Allowed')

                self.authorised = True
                print(player_details['Settings']['UpKey'])
                self.up_key_inp.insert(0,player_details['Settings']['UpKey'])
                self.down_key_inp.insert(0,player_details['Settings']['DownKey'])
                self.right_key_inp.insert(0,player_details['Settings']['RightKey'])
                self.left_key_inp.insert(0,player_details['Settings']['LeftKey'])
                return 1
        self.authorised = False





    def clear_entries(self):
        for entry in self.entries_to_clear:
            entry.delete(0,'end')


    def write_info(self):
        if not self.keys_valid():
            messagebox.showinfo(title='Oops', message="Make sure all key Fields match the guidlines and are filled")
        else:

            with open('data.json','r') as data_file:


                data = json.load(data_file)

                # Make a copy of the players details as a dictionary
                player_dict_to_update = data[self.player_name_inp.get()]





                # Update our copy of the player details with the new values

                player_dict_to_update['Settings']['UpKey'] = self.up_key_inp.get()
                player_dict_to_update['Settings']['DownKey'] = self.down_key_inp.get()
                player_dict_to_update['Settings']['RightKey'] = self.right_key_inp.get()
                player_dict_to_update['Settings']['LeftKey'] = self.left_key_inp.get()


                new_data = {self.player_name_inp.get(): player_dict_to_update}
                data.update(new_data)

                with open('data.json','w') as data_file:
                    data.update(new_data)
                    json.dump(data, data_file,indent=4)
                    self.clear_entries()
                    self.close_self()






    def close_self(self):
        self.window.destroy()
        self.close = True

    def boss_up(self):
        self.close_self()
        self.boss = True

    def make_valid_keys(self):
        self.valid_keys = [
    # Alphabet keys
    *list("adefghijklmnoqrsuvwxyz"),   # Lowercase letters
    *list("ADEFGHIJKLMNOQRSUVWXYZ"),   # Uppercase letters

    # Number keys
    "0", "1", "2", "3", "4", "5", "6", "7", "8", "9",

    # Function keys
    "F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8", "F9", "F10", "F11", "F12",

    # Arrow keys
    "Up", "Down", "Left", "Right",

    # Control keys
    "space",       # Space bar
    "Return",      # Enter key
    "BackSpace",   # Backspace key
    "Escape",      # Escape key
    "Tab",         # Tab key

    # Other common keys
    "Insert", "Delete", "Home", "End", "PageUp", "PageDown"
]


    def keys_valid(self):
        for entry in self.entries_to_clear:
            if entry.get() in self.valid_keys:
                pass
            else:
                return False

        return True











