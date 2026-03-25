#used for calculating area for frames
import game_config

def height_prct(percentage):
    return (game_config.height/100)*percentage



def width_prct(percentage):
    return (game_config.width/100)*percentage

print (width_prct(100))