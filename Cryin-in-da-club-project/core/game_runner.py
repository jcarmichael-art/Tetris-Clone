'''game event handler'''

import pygame, sys, random, numpy as np, helpers
from pathlib import Path
from board import Board

def main():
    #game settings
    #possible feature: custom mode where you can have a custom sized game board
    #score points based on row length and row count to reward playing on bigger custom boards
    width = 10
    height = 20
    board_size = (width + 2, height + 4)
    resolution = ((board_size[0] - 2) * 30 + 250, board_size[1] * 30)
    background_color = (0, 0, 0)


    #make window
    pygame.init()
    monitor = pygame.display.set_mode((resolution))
    monitor.fill(background_color)
    pygame.display.update()
    pygame.display.set_caption('Notris')


    #initalize music
    pygame.mixer.init()
    playlist = ['719393__gregorquendel__tetris-theme-korobeiniki-arranged-for-piano.mp3', 'track1.wav']

    #make a clock to keep game time consistent?
    clock = pygame.time.Clock()
    fall_timex = 0
    fall_speedx = 40
    fall_timey = 0
    fall_speedy = 500
    time_since_press = 0
    first_press = 150

    #input booleans
    fast_drop = False
    side_right = False
    side_left = False

    #build game board and test print
    game_board = Board(board_size)

    #pull highscore from database
    high_score = helpers.pull_scores()

    #font for messages
    font = pygame.font.SysFont('Impact', 30)
    font2 = pygame.font.SysFont('Calibri', 30)
    font3 = pygame.font.SysFont('Impact', 50)

    #game messages
    img = font2.render(str(' ← Move Left\n → Move Right\n ↑ Rotate\n ↓ Hard Drop'), True, game_board.colors[8])
    img2 = font3.render(str('Press Any Button To Start'), True, game_board.colors[8])
    img3 = font3.render(str('Game Over\n\n    Again?'), True, game_board.colors[8])

    #constant loop can only be broken from closing the game window
    while True:
        #pregame
        while not game_board.is_alive:
            monitor.blit(img2, (game_board.width * 30 / 2 - 160, game_board.height * 30 / 2 - 20 ))
            for event in pygame.event.get():
                
                #exits game window and python script on window close
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    game_board.is_alive = True
                    monitor.fill(background_color)
            pygame.display.update()

        monitor.blit(img, (game_board.width * 30, (game_board.height * 30) - 200))  
        helpers.draw_score(game_board, font, monitor, high_score)
        

        #actual game loop
        while game_board.is_alive:

            current_score = game_board.score
            x_delta = 0
            
            fall_timex += clock.get_rawtime()
            fall_timey += clock.get_rawtime()
            time_since_press += clock.get_rawtime()
            clock.tick()
            #run events 
            for event in pygame.event.get():
                
                #exits game window and python script on window close
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                #rotate
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        fall_timey = 0
                        helpers.rotate(game_board) 
                        game_board.fall()       
                        helpers.screen_update(game_board, monitor)
                        pygame.display.update()       

                #play music
                if not pygame.mixer.music.get_busy(): #get_busy will return false if no music
                    random_track = random.choice(playlist)
                    script_path = Path(__file__).resolve().parent
                    track_path = script_path / 'music' / random_track
                    print(track_path)
                    random_song = track_path
                    try:
                        pygame.mixer.music.load(random_song)
                        pygame.mixer.music.play()
                    except pygame.error as error:
                        print(f'{random_song} could not be loaded ERROR: {error}') #error is just telling error type

                #stepover that also enables slide timer
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN:
                        fast_drop = True
                    if event.key == pygame.K_RIGHT:
                        side_right = True
                        x_delta = 1
                        game_board.move_x(x_delta)
                        helpers.screen_update(game_board, monitor)
                        pygame.display.update()
                        time_since_press = 0
                    if event.key == pygame.K_LEFT:
                        side_left = True
                        x_delta = -1
                        game_board.move_x(x_delta)
                        helpers.screen_update(game_board, monitor)
                        pygame.display.update()
                        time_since_press = 0

                #turns off slide or hard drop when key is released 
                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_DOWN:
                        fast_drop = False
                    if event.key == pygame.K_RIGHT:
                        side_right = False
                    if event.key == pygame.K_LEFT:
                        side_left = False

            #x slide
            if fall_timex >= fall_speedx and time_since_press >= first_press:
                fall_timex = 0

                if side_right:
                    x_delta = 1
                    game_board.move_x(x_delta)
                    helpers.screen_update(game_board, monitor)
                    pygame.display.update()
                elif side_left:
                    fall_timex = 0
                    x_delta = -1
                    game_board.move_x(x_delta)
                    helpers.screen_update(game_board, monitor)
                    pygame.display.update()

            #fall tick based on time
            if fall_timey >= fall_speedy:
                fall_timey = 0
                helpers.clear_last_frame(game_board)
                game_board.fall()  
                helpers.screen_update(game_board, monitor)
                helpers.draw_score(game_board, font, monitor, high_score)
                pygame.display.update()

                
            #hard drop
            if fast_drop == True and fall_timey >= 50:
                fall_timey = 0
                game_board.fall()
                helpers.screen_update(game_board, monitor)
                pygame.display.update()
                helpers.draw_score(game_board, font, monitor, high_score)

            if game_board.score > current_score:
                if game_board.score == current_score + 1125:
                    notris = script_path / 'sound_effects/notris.wav'
                    pygame.mixer.Sound(notris).play()
                else:
                    line_clear = script_path / 'sound_effects/line_clear.wav'
                    pygame.mixer.Sound(line_clear).play()


        monitor.fill(background_color)
        pygame.display.update() 
        helpers.add_score(game_board.score)
        high_score = helpers.pull_scores()

        while not game_board.is_alive:
            fast_drop = False
            side_left = False
            side_right = False
            pygame.mixer.music.stop()

            monitor.blit(img3, (game_board.width * 30 / 2 - 10, game_board.height * 30 / 2 - 20 ))

            for event in pygame.event.get():
            
                #exits game window and python script on window close
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    monitor.fill(background_color)
                    game_board = Board(board_size)
                    game_board.is_alive = True

            pygame.display.update() 

        
if __name__ == '__main__':
    main()
               
                    
