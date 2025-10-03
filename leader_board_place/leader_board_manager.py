
"""
This module provides the `LeaderBoardManager` class, which manages the leaderboard interface
for the game. The leaderboard displays player rankings, positions, ranks, and trophies based
on data stored in a JSON file.

Classes:
    - LeaderBoardManager: Handles the creation and display of the leaderboard UI, loading
      player data, and providing navigation options.

Dependencies:
    - tkinter: For creating the graphical user interface.
    - ttk (from tkinter): For styling the leaderboard table.
    - json: For loading player data from a JSON file.
"""



from tkinter import *
from tkinter import ttk
import json






class LeaderBoardManager:
    def __init__(self):
        self.window = Tk()
        self.window.title('Leader Board')
        self.window.config(padx=20, pady=40, bg='black')
        self.window.geometry("625x502")
        self.window.bind("b", lambda event: self.boss_up())
        self.lb_data = []
        self.boss = False

        self.close = False
        self.back_to_menu_btn = Button(text='Back', width=12, command=self.close_self)
        self.back_to_menu_btn.place(x=0,y=-20)

        style = ttk.Style()


        style.configure("Treeview", font=("Arial", 12), foreground="White")  # Data font and text color


        style.configure("Treeview.Heading", font=("Arial", 14, "bold"), foreground="#3FDC69")  # Heading font and text



        columns = ("Player", "Position", "Rank",'Trophies')







        with open('data.json','r') as data_file:

            players = json.load(data_file)
            sorted_players = sorted(players.items(), key=lambda item: item[1]['Trophies'], reverse=True)
            i = 0
            if len(sorted_players) > 4:
                sorted_players = sorted_players[0:5]
            height = len(sorted_players) * 1
            self.tree = ttk.Treeview(self.window, columns=columns, show="headings", height=height)
            for col in columns:
                self.tree.heading(col, text=col)
                self.tree.column(col, width=100, anchor="center")

            for player_name, player_det in sorted_players:


                self.fill_player_details(index=i,player_details=player_det,player_name=player_name)

                i += 1


        for row in self.lb_data:
            self.tree.insert("", "end", values=row)

        # Pack the Treeview
        self.tree.place(x=90,y=30)


        self.window.mainloop()




    def fill_player_details(self,index,player_details,player_name):
        pl_pos = str(index + 1)

        if index == 0:
            pl_pos += 'st'
        elif index == 1:
            pl_pos += 'nd'
        elif index == 2:
            pl_pos += 'rd'
        else:
            pl_pos += 'th'

        pl_name = player_name

        pl_rank = player_details['Rank']
        pl_trophies = player_details['Trophies']
        pl_data = (pl_name,pl_pos,pl_rank,pl_trophies)
        self.lb_data.append(pl_data)





    def close_self(self):
        self.window.destroy()
        self.close = True

    def boss_up(self):
        self.close_self()
        self.boss = True
