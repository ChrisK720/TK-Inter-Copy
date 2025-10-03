"""
This module provides the `SpecialsManager` class, which manages the Specials page interface
for the game. The Specials page displays cheat codes and keyboard shortcuts that players
can use during the game.

Classes:
    - SpecialsManager: Handles the creation and management of the Specials page UI.

Dependencies:
    - tkinter: For creating the graphical user interface.
"""

from tkinter import *






class SpecialsManager:
    def __init__(self):
        self.window = Tk()
        self.window.title('Specials')
        self.window.config(padx=20, pady=20, bg='white')
        self.window.geometry("625x502")
        self.window.bind("b", lambda event: self.boss_up())
        self.boss = False

        self.close = False


        self.canvas = Canvas(width=625,height=502,bg='white',highlightthickness=0)
        self.canvas.grid(row=0,column = 0, columnspan=6, rowspan=6)


        self.cheat_code1_label = Label(self.window, text="• 10 second shield: CCT", font=("Arial", 18,"bold"), fg="blue", bg='White')
        self.cheat_code1_label.place(x=160, y=70)

        self.cheat_code2_label = Label(self.window, text="• 10 second Double speed: TTC", font=("Arial", 18,"bold"), fg="blue", bg='White')
        self.cheat_code2_label.place(x=160, y=140)

        self.boss_key_label = Label(self.window, text="• Boss Key: B", font=("Arial", 18,"bold"), fg="blue", bg='White')
        self.boss_key_label.place(x=160, y=210)

        self.back_to_menu_btn = Button(text='Back', width=12, command=self.close_self)
        self.back_to_menu_btn.place(x=0,y=0)


        self.window.mainloop()








    def close_self(self):
        self.window.destroy()
        self.close = True

    def boss_up(self):
        self.close_self()
        self.boss = True
