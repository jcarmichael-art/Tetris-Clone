'''Board handles all game board related functions. (line_clearing, scoring, is_alive, board_tick)'''
import pygame, sys, numpy as np, helpers



class Board():
    '''All board operations happen here (not to be confused with event handling. That happens in game_runner.py)'''
    def __init__(self, board_size):
        self.is_alive = True
        self.score = 0
        #customize board dimensions and cell sized based on resolution and requested board size
        self.width = board_size[0]
        self.height = board_size[1]
        #all possible block colors
        self.colors = helpers.create_colors()
        self.box_size = 30
        self.board = [[0 for _ in range(0, self.width)] for _ in range(0, self.height)]
        self.y_pos = 0
        self.x_pos = int(self.width / 2)
        self.last_x_pos = self.x_pos
        self.new_block = helpers.translator()
        self.mock_array = self.new_block.reshape_random_block()


        #self.mock_array = np.array([[0, 2, 0],
        #                            [2, 2, 2],
        #                            [0, 0, 0]])
        self.last_block = self.mock_array

    def move_x(self, x_delta):
        
        block = self.mock_array
        x_target = self.x_pos + x_delta 
        can_move_side = True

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
                    if block[row][column] != 0 and x_target - column < 6 and x_target + column > 0:
                        self.x_pos = x_target
                        self.last_x_pos = self.x_pos
                        
                        helpers.fall_tick(self)


        helpers.redraw_frame(self)


    def fall(self):
        '''Handles block falling and user movement'''
        
        block = self.mock_array
        next_y = self.y_pos + 1
        can_move_down = True
        can_move_side = True

        #clear last frame of current piece
        helpers.clear_last_frame(self)
        self.last_x_pos = self.x_pos

        #find out if the block can move down or not
        try:

            for row in range(len(block)):
                for column in range(len(block)):
                    if block[row][column] != 0:
                        if self.board[next_y + row][self.x_pos + column] != 0:
                            can_move_down = False
                            #print('down fail')
        except:
            self.x_pos = self.x_pos - 1
            for row in range(len(block)):
                for column in range(len(block)):
                    if block[row][column] != 0:
                        if self.board[next_y + row][self.x_pos + column] != 0:
                            can_move_down = False
                            #print('down fail')

        #place block at new fall position and increment the y position
        if can_move_down:
            self.y_pos = next_y
            helpers.fall_tick(self)
            #print('fall tick')

        #redraw block at last fall position
        else:
            helpers.redraw_frame(self)

        #update positions
            self.y_pos = 0
            self.new_block = helpers.translator()
            self.mock_array = self.new_block.reshape_random_block()
            self.x_pos = 4
            helpers.line_clear(self)
        self.last_x_pos = self.x_pos
        self.last_block = self.mock_array

def main():
    pass

if __name__ == '__main__':
    main()
        