from tkinter import *
from tkinter import messagebox
from random import shuffle,choice, randint
import pyperclip
import json
from json import JSONDecodeError

# This is the sign up manager that handles the sign up functionality for a user
# A user has: Name, Email, Password, Rank, Trophies
# This class is instantiated and its methods called appropriately in game_solutions.py

LETTERS = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
NUMBERS = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
SYMBOLS = ['!', '#', '$', '%', '&', '(', ')', '*', '+']


class SignUpManager:
    """
    A class to handle user sign-up functionality, allowing new users to register by providing their
    name, email, and password. The class handles user data, including validation and storing the information
    in a JSON file.

    Attributes:
        window (Tk): The tkinter window for the sign-up interface.
        entries_to_clear (list): A list of entry widgets that need to be cleared after submission.
        close (bool): A flag indicating whether the window has been closed.
        boss (bool): A flag indicating whether the boss mode is active.

    Methods:
        __init__(self): Initializes the sign-up window and its components, including labels, inputs, and buttons.
        generate_pass(self): Generates a random password with letters, symbols, and numbers, and copies it to the clipboard.
        clear_entries(self): Clears the input fields in the window.
        write_info(self): Validates and saves user information to a JSON file after checking for duplicates and limits.
        boss_up(self): Closes the window and activates boss mode.
        close_self(self): Closes the sign-up window.
    """
    def __init__(self):
        self.window = Tk()
        self.window.title('Sign Up')
        self.window.bind("b", lambda event: self.boss_up())
        self.window.config(padx=50, pady=50, bg='white')
        self.window.geometry("625x502")
        self.entries_to_clear = []
        self.close = False
        self.boss = False

        self.canvas = Canvas(width=625,height=502,bg='white',highlightthickness=0)
        self.canvas.grid(row=0,column = 0, columnspan=12, rowspan=12)

        self.back_to_menu_btn = Button(text='Back', width=12, command=self.close_self)
        self.back_to_menu_btn.place(x=0,y=-30)


        # 'name' label and input widget
        self.name_label = Label(text='Name')
        self.name_label.grid(row=0,column=0)

        self.input_name = Entry(width=35)
        self.input_name.grid(row=0,column=1, columnspan=2)
        self.entries_to_clear.append(self.input_name)


        # Email/Username label and input widget:
        self.eml_use_na_lab = Label(text='Email')
        self.eml_use_na_lab.grid(row=1, column=0)
        self.eml_inp = Entry(width=35)
        self.eml_inp.grid(row=1,column=1,columnspan=2)



        # Password label and input widget:
        self.pass_lable = Label(text='password')
        self.pass_lable.grid(row=2,column=0)
        self.pass_inp = Entry(width=22)
        self.pass_inp.grid(row=2,column=1)
        self.entries_to_clear.append(self.pass_inp)

        self.gen_pass_btn = Button(text='Generate Password', command=self.generate_pass)
        self.gen_pass_btn.grid(row=2,column=2)


        # Add btn
        self.add_btn = Button(text='Submit', width=36, command=self.write_info)
        self.add_btn.grid(row=3,column=1, columnspan=2)




        self.window.mainloop()

    def generate_pass(self):



        password_list = []

        password_list = password_list + [choice(LETTERS) for char in range(randint(8, 10))]
        password_list = password_list + [choice(SYMBOLS) for char in range(randint(2, 4))]
        password_list = password_list + [choice(NUMBERS) for char in range(randint(2, 4))]


        shuffle(password_list)

        password = ''.join(password_list)


        self.pass_inp.delete(0,'end')
        self.pass_inp.insert(0,password)
        self.window.clipboard_clear()   # Clear the clipboard
        self.window.clipboard_append(password)  # Add the text to the clipboard
        self.window.update()

    def clear_entries(self):
        for entry in self.entries_to_clear:
            entry.delete(0,'end')

    def write_info(self):

        name = self.input_name.get()
        email = self.eml_inp.get()
        passwd = self.pass_inp.get()
        injection = False
        space_limit = False
        new_data = {
            name: {
                "Email":email,
                "Password": passwd,
                "Rank":"Bronze 🥉",
                "Trophies":0,
                "PracticeDetails":{
                    "Crosses":0
                },
                "Settings":{
                    "UpKey":"Up",
                    "DownKey":'Down',
                    "RightKey":'Right',
                    "LeftKey":'Left'
                }

            }
        }
        # This try statement sets up the injection protection it is the caught by the elif injection, if all is okay the else statement runs
        try:
                with open('data.json','r') as data_file:

                    data = json.load(data_file)
                    existing_name = data.get(name)
                    player_names = list(data.keys())

                    if len(player_names) == 12:
                        space_limit = True
                    if existing_name:
                        injection = True

        except (FileNotFoundError,JSONDecodeError):
            pass

        if len(name) == 0 or len(passwd) == 0:
            messagebox.showinfo(title='Oops', message="Please Make sure you haven't left any fields empty.")
        elif injection:
            messagebox.showinfo(title='Oops', message="Player already exists")
        elif space_limit:
            messagebox.showinfo(title='Oops', message="Player Limit Reached")






        else:
            try:
                with open('data.json','r') as data_file:

                    data = json.load(data_file)

            except (FileNotFoundError,JSONDecodeError):
                with open('data.json','w') as data_file:
                    json.dump(new_data, data_file,indent=4)
            else:
                with open('data.json','w') as data_file:
                    data.update(new_data)
                    json.dump(data, data_file,indent=4)
            finally:
                self.clear_entries()
                self.close_self()

    def boss_up(self):
        self.close_self()
        self.boss = True

    def close_self(self):
        self.window.destroy()
        self.close = True










