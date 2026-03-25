from tkinter import Button,Label
import game_config
import sys  #exit game when we click mine
import ctypes  #used to pop up end game or lose game massage
import random #import to select random cells as mines 
#we will use it for creating buttons

class Cell:
    all= []
    cell_count= game_config.cell_count
    remaining_count_lable_obj = None
    def __init__(self,x,y, is_mine=False):
        self.is_mine= is_mine
        self.is_opened = False
        self.is_mine_candidates = False
        self.cell_btn_object= None
        self.x=x
        self.y=y
        #append object in class
        Cell.all.append(self)
    
    #creatin function to see cells texts instead of id in terminal
    def __repr__(self):
        return f"cell:{self.x},{self.y}"

    def creat_btn_object(self,location):
        btn= Button(
            location,
            width=12,
            height=4,
            # text=f'{self.x},{self.y}'
            
        )
        self.cell_btn_object= btn
        #creating actions on clicks
        btn.bind('<Button-1>', self.left_click)

        btn.bind('<Button-3>',self.right_click)

    def right_click(self,event):    #when we right click it changes colour (this whole used for help if we think any cell is mine we can mark by right click )
       if not self.is_mine_candidates:
           self.cell_btn_object.configure(
               bg='orange'
           )
           self.is_mine_candidates = True
       else:   #systembuttonface used to give default button color like redo orignal color when we click again riht clicl
           self.cell_btn_object.configure(
               bg='SystemButtonFace'
           )
           self.is_mine_candidates = False

    
    def show_mine(self):  # turns cell red or end gme and tell we click n mine
        self.cell_btn_object.configure(bg='red')
        ctypes.windll.user32.MessageBoxW(0, "You Lose the Game", "Game Over", 0)  #shows message box game over
        sys.exit()  #Exit the game 
 
    def left_click(self,event):
        if self.is_mine:
            self.show_mine()
        else:
            if self.surrounded_mines_count == 0:     #whwnever i shows zero mines in surrounding  all surrounded cells opens
                for cell_obj in self.surrounded_cells:
                    cell_obj.show_cell()
            self.show_cell()

            #winning messsage
            if Cell.cell_count == game_config.count:
                ctypes.windll.user32.MessageBoxW(0, "Cogratulations! You Won the Game", "Game Over", 0)

        

        #doing to make sure click does not effect on opend cells
        self.cell_btn_object.unbind('<Button-1>') #for left click
        self.cell_btn_object.unbind('<Button-3>') #for right click

    def get_cell_by_axis(self,x,y): #return a cell object according to x and y value
        for cell in Cell.all:
            if cell.x == x and cell.y == y:
                return cell
    @property    #use prperty to make it rad only and we can use it as attribute now
    def surrounded_cells(self):    #building logic to see surrounded cells
         cells=[
            self.get_cell_by_axis(self.x-1,self.y-1),
            self.get_cell_by_axis(self.x-1,self.y),
            self.get_cell_by_axis(self.x-1,self.y+1),
            self.get_cell_by_axis(self.x,self.y-1),
            self.get_cell_by_axis(self.x+1,self.y-1),
            self.get_cell_by_axis(self.x+1,self.y),
            self.get_cell_by_axis(self.x+1,self.y+1),
            self.get_cell_by_axis(self.x,self.y+1),

        ]
         cells = [cell for cell in cells if cell is not None]  #to remove none cells 
         return cells
    @property
    def surrounded_mines_count(self):
        counter = 0
        for cell in self.surrounded_cells:
            if cell.is_mine:
                counter+= 1

            
        return counter
    @staticmethod              #created to tell how many cells left tto open
    def remaining_count_lable(location):
        lbl=Label(
            location,
            text=f"Cells left: {Cell.cell_count}",
            font=("", 19),
            bg="gray",
            fg= "white"
        )
        Cell.remaining_count_lable_obj = lbl

    def show_cell(self): 
        if not self.is_opened:
            Cell.cell_count -= 1        #used to dcreae remaining cell count by one
            self.cell_btn_object.configure(text=self.surrounded_mines_count)  #help to see surrounding mines number when we click
            
     #replace count to new onw when we click 
        if Cell.remaining_count_lable_obj:
            Cell.remaining_count_lable_obj.configure(
                text=f"Cells left: {Cell.cell_count}"
            )
        #Marked cell as opened
        self.is_opened = True
        
        #doing for that if we clicked left on a marked cell color changes to orignal
        self.cell_btn_object.configure(
            bg='SystemButtonFace'
        )
    


   

   



    @staticmethod
    def randomize_mines():    #we gonna use random library we imported  #in random sample method irt we give list of elements and then amount to select
        picked_cells = random.sample(
                Cell.all, game_config.count
        )
        for picked_cell in picked_cells:
            picked_cell.is_mine = True