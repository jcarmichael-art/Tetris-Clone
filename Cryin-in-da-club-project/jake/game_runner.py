'''game event handler'''

import pygame, sys, random, numpy as np, helpers
from pathlib import Path
from board import Board


#game settings
#possible feature: custom mode where you can have a custom sized game board
#score points based on row length and row count to reward playing on bigger custom boards
board_size = (10 + 2, 24)
resolution = ((board_size[0] - 2) * 30 + 150, board_size[1] * 30)
background_color = (0, 0, 0)


#make window
pygame.init()
monitor = pygame.display.set_mode((resolution))
monitor.fill(background_color)
pygame.display.update()
pygame.display.set_caption('Notris')

#initalize music
pygame.mixer.init()
playlist = ['track1.wav']

#make a clock and delta time?
clock = pygame.time.Clock()
fall_timex = 0
fall_speedx = 60
fall_timey = 0
fall_speedy = 500
fast_drop = False

#build game board and test print
game_board = Board(resolution, board_size)



#actual game loop
while True:
    #run events 
    x_delta = 0
    
    fall_timex += clock.get_rawtime()
    fall_timey += clock.get_rawtime()
    clock.tick()

    for event in pygame.event.get():
        
        #exits game window and python script on window close
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()


    #rotate
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                helpers.rotate(game_board) 
                game_board.fall()              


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
                print(f'{random_song} could not be loaded ERROR: {error}') #error is just telling error type


    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_DOWN:
            fast_drop = True
    if event.type == pygame.KEYUP:
        if event.key == pygame.K_DOWN:
            fast_drop = False


    if fall_timex >= fall_speedx:
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT:
                x_delta = 1
                game_board.move_x(x_delta)  

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                x_delta = -1
                game_board.move_x(x_delta)  
        fall_timex = 0

        helpers.screen_update(game_board, monitor)
        pygame.display.update()


    #fall tick based on time
    if fall_timey >= fall_speedy:
        fall_time = 0
        helpers.clear_last_frame(game_board)
        game_board.fall()
        fall_timey = 0    
        helpers.screen_update(game_board, monitor)
        pygame.display.update()


    
    #hard drop
    if fast_drop == True and fall_timey >= 50:
        fall_timey = 0
        x_delta = 0
        game_board.fall()
        helpers.screen_update(game_board, monitor)
        pygame.display.update()
        


    helpers.screen_update(game_board, monitor)
    pygame.display.update()


               
                    
