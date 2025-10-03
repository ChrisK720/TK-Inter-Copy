from turtle import Turtle

STARTING_POSITION_BOTTOM = (0, -280)
STARTING_POSITION_UP = (0, 280)
STARTING_POSITION_RIGHT = (280,0)
STARTING_POSITION_LEFT = (-280,0)

DIRECTIONS = [90,180,270,360]
MOVE_DISTANCE = 10



class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.shape('turtle')
        self.speed(0)
        self.penup()
        self.dir_ind = 0
        self.end_pos_x = 0
        self.end_pos_y = 280
        self.move_speed = 10
        
        self.make_dir_checker_dict()
        
        


       
    def move_up(self):
        self.goto(self.xcor(), self.ycor() + self.move_speed)
    
    def move_down(self):
        self.goto(self.xcor(), self.ycor() - self.move_speed)

    def move_right(self):
        self.goto(self.xcor() + self.move_speed, self.ycor())

    def move_left(self):
        self.goto(self.xcor() - self.move_speed, self.ycor())
    

    def check_dir_90_end(self):
        if self.ycor() > 280:
            return True
        else:
            return False
    
    def check_dir_180_end(self):
        if self.xcor() < -280:
            return True
        else:
            return False
    def check_dir_270_end(self):
        if self.ycor() < -280:
            return True
        else:
            return False
    def check_dir_360_end(self):
        if self.xcor() > 280:
            return True
        else:
            return False
        
    def make_dir_checker_dict(self):
        self.dir_checker_dict = {
                "90": self.check_dir_90_end,
                "180": self.check_dir_180_end,
                "270": self.check_dir_270_end,
                "360": self.check_dir_360_end,
            }
    

    def set_dir(self, new=False, from_save=False,from_save_dir=None):
        if new:
            if self.dir_ind == len(DIRECTIONS) - 1:
                self.dir_ind = 0

            elif self.dir_ind < len(DIRECTIONS) - 1:
                self.dir_ind += 1
        if not from_save:
            self.dir = DIRECTIONS[self.dir_ind]
            self.seth(self.dir)
            self.place(direction = self.dir)

        elif from_save:
            self.dir = from_save_dir
            self.seth(self.dir)
            self.place(direction= self.dir)


    

    def place(self, direction):
        if direction == 90:
            self.goto(STARTING_POSITION_BOTTOM)
            self.end_pos_x = 0
            self.end_pos_y = 280
        elif direction == 180:
            self.goto(STARTING_POSITION_RIGHT)
            self.end_pos_x = -280
            self.end_pos_y = 0
        elif direction == 270:
            self.goto(STARTING_POSITION_UP)
            self.end_pos_x = 0
            self.end_pos_y = -280
        elif direction == 360:
            self.goto(STARTING_POSITION_LEFT)
            self.end_pos_x = 280
            self.end_pos_y = 0
    

        
        

