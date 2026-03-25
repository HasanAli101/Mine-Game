from tkinter import *  #for making the game useful classes in this 
import game_config #for height and width and other information 
import utills #for calculations in percentage 
from btn import Cell #import for making buttons and describing behaviour


root = Tk()   #for creating backgrount surface of game
root.geometry(f'{game_config.width}x{game_config.height}') #for setting ratio of surface
root.title('Mines Game Project') #for changing title on top left side 
root.resizable(False, False) #to stop resizing the window of game
root.configure(bg="dark gray") #for changing backgroud color of surface

#creating frame to dividing in sections
upper_frame = Frame(
    root,
    bg = 'blue',
    width=utills.width_prct(100),
    height=utills.height_prct(20)
)
#Adding title in upper frame
Game_title = Label(
    upper_frame,
    bg='black',
    fg='white',
    font=('', 50),
    text= 'MINES GAME'
)
Game_title.place(
    x=utills.width_prct(22),
    y= 20
)
#deciding from where the frame will start
upper_frame.place(x=0,y=0)
#creating left frame
left_frame =Frame(
    root,
    bg = 'black',
    width= utills.width_prct(20),
    height=utills.height_prct(80)
)
#placement of left frame
left_frame.place(x=0,y=112)
#center frame area where mines will be
center_frame=Frame (
    root,
    bg= 'gray',
    width=utills.width_prct(80),
    height=utills.height_prct(80)
)

center_frame.place(x=144,y=112)
#creating button through loop
for x in range(game_config.grid):
    for y in range(game_config.grid):
        c1= Cell(x,y)
        c1.creat_btn_object(center_frame)
        c1.cell_btn_object.grid(
            column=x,row=y
        )

#remainig cells
Cell.remaining_count_lable(left_frame)
Cell.remaining_count_lable_obj.place(x=0,y=0)

# print(Cell.all)              #used tosee all objects
Cell.randomize_mines()
# for c in Cell.all:          #to check  random cells are mine or not
#     print(c.is_mine)




root.mainloop()