
"""
This module provides the `BossManager` class, which manages the Boss mode interface
in the Crossy Spinny game. The Boss mode introduces a themed background and handles
the transition to and from this special mode.

Classes:
    - BossManager: Handles the creation and management of the Boss mode interface.

Dependencies:
    - tkinter: For creating the graphical user interface.
    - tkinter.messagebox: For displaying any pop-up messages (if needed in the future).
"""

from tkinter import *
from tkinter import messagebox




BG_IMG_FILE_PATH = 'CrossySpinnyBossBgImg.png'

class BossManager:
    def __init__(self):
        self.window = Tk()
        self.window.title('Accounts')
        self.window.config(padx=20, pady=20, bg='white')


        self.close = False
        bg_img = PhotoImage(file=BG_IMG_FILE_PATH)


       # Set window size to match the background image
        self.window.geometry(f"{bg_img.width()}x{bg_img.height()}")

        # Set the background image
        background_label = Label(self.window, image=bg_img)
        background_label.place(x=0, y=0, relwidth=1, relheight=1)


        self.window.mainloop()








    def close_self(self):
        self.window.destroy()
        self.close = True
