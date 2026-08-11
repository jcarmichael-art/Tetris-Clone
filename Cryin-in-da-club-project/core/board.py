'''Board is the handler for the notris board, it handles x and y positions and movements and store the notris board itself'''
import pygame, sys, numpy as np, helpers


class Board():
    '''All board operations happen here (not to be confused with event handling. That happens in game_runner.py)'''
    def __init__(self, board_size):
        self.is_alive = False
        self.score = 0.0
        self.width = board_size[0]
        self.height = board_size[1]
        self.colors = helpers.create_colors()
        self.box_size = 30
        self.board = [[0 for _ in range(0, self.width)] for _ in range(0, self.height)]
        self.y_pos = 0
        self.x_pos = int(self.width / 2)
        self.last_x_pos = self.x_pos
        self.new_block = helpers.translator()
        self.mock_array = self.new_block.reshape_random_block()
        self.last_block = self.mock_array

    def move_x(self, x_delta):
        #set variables
        block = self.mock_array
        x_target = self.x_pos + x_delta 
        can_move_side = True

        #clear the last frame so the active block does not interfer with checks
        helpers.clear_last_frame(self)
        self.last_x_pos = self.x_pos

        if x_delta != 0:
            for row in range(len(block)):
                for row in range(len(self.mock_array)):
                    for column in range(len(self.mock_array[0])):
                        if block[row][column] != 0:
                            if x_target + column >= len(self.board[0]) or x_target + column < 0 or self.board[self.y_pos + row][x_target + column] != 0:
                                can_move_side = False

            #update x position with x delta if side movement is possible
            if can_move_side:
                self.x_pos = x_target
                for column in range(len(block)):
                    if block[row][column] != 0:
                        self.x_pos = x_target
                        self.last_x_pos = self.x_pos
                        helpers.draw_frame(self)
            
        helpers.redraw_frame(self)


    def fall(self):
        '''Handles block falling and user movement'''
        #set variables
        block = self.mock_array
        next_y = self.y_pos + 1
        can_move_down = True

        #clear last frame of current piece and update last position
        helpers.clear_last_frame(self)
        self.last_x_pos = self.x_pos

        #find out if the block can move down or not
        for row in range(len(block)):
            for column in range(len(block)):
                if block[row][column] != 0:
                    if self.board[next_y + row][self.x_pos + column] != 0:
                        can_move_down = False

        #block can fall
        if can_move_down:
            self.y_pos = next_y
            helpers.draw_frame(self)

        #block can no longer fall
        else:
            helpers.redraw_frame(self)
            #reset positions
            self.y_pos = 0
            self.x_pos = int(self.width / 2)

            #aqires a new block from the sql databse
            self.new_block = helpers.translator()

            #convert queried block into a numpy matrix
            self.mock_array = self.new_block.reshape_random_block()

            #check if there are any complete lines
            helpers.line_clear(self)

        self.last_x_pos = self.x_pos
        self.last_block = self.mock_array
