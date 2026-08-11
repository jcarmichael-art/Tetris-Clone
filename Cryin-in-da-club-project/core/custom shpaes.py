import pygame,random,sys
import  board as board
import helpers as helpers
from pathlib import Path




width, height = 600, 600
board_color = (87, 61, 122)

rows, cols = 8, 8
cell_width = width // cols
cell_height = height // rows



pygame.init()
window = pygame.display.set_mode((width, height))
window.fill(board_color)
pygame.display.update()
pygame.display.set_caption('custom block maker name') #not name just placeholder till come up with somthing


pygame.mixer.init()
playlist = ['track1.wav']


saved_cell = set()
running = True
last_song = None
while running:

    for event in pygame.event.get():
        
        if event.type == pygame.QUIT:
            running = False

        if not pygame.mixer.music.get_busy(): #get_busy will return false if no music
            random_track = random in range(0, len(playlist))
            script_path = Path(__file__).resolve().parent
            track_path = script_path / 'music' / playlist[random_track]
            print(track_path)
            random_song = track_path
            try:
                pygame.mixer.music.load(random_song)
                pygame.mixer.music.play()
            except pygame.error as error:
                print(f'{random_song} could not be loaded ERROR: {error}')

        
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Left click
                mouse_x, mouse_y = pygame.mouse.get_pos()
                clicked_col = int(mouse_x // cell_width)
                clicked_row = int(mouse_y // cell_height)
                cell = (clicked_row, clicked_col)
                if cell in saved_cell:
                    saved_cell.remove(cell)
                else:
                    saved_cell.add(cell)  
                print(f"Saved cell: {saved_cell}")
                    
    window.fill(board_color)
    for r in range(rows):
        for c in range(cols):
            rect = pygame.Rect(c * cell_width, r * cell_height, cell_width, cell_height)
            

            if (r, c) in saved_cell:
                pygame.draw.rect(window, (128, 0, 128), rect)  # Highlight color
            else:
                pygame.draw.rect(window, (0, 0, 0), rect)  # Default color
                
            pygame.draw.rect(window, (200, 200, 200), rect, 1)  # Border
    pygame.display.flip()
    
