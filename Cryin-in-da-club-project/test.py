import core.helpers as ch
import core.custom_shpaes as cs
import pygame

def test_translator():
    block = ch.translator()
    info = block.reshape_random_block()
    assert len(info) == 3
    
def test_piece_finder():
    try:
        numbers = ch.piece_finder()
        assert len(numbers) == 8
    except:
        assert len(numbers) == 9
   
def test_save_block(): 
    board_color = (87, 61, 122)
    width, height = 600, 600
    full_canvas = pygame.Rect(0, 0, width, height)
    window = pygame.display.set_mode((width, height))
    window.fill(board_color)
    x = cs.save_block((width,height),full_canvas ) 
    assert x == int
        
