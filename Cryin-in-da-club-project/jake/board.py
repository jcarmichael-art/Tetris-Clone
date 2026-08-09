'''Board handles all game board related functions. (line_clearing, scoring, is_alive, board_tick)'''
import pygame, sys, numpy as np, helpers



class Board():
    '''All board operations happen here (not to be confused with event handling. That happens in game_runner.py)'''
    def __init__(self, resolution, board_size):
        self.is_alive = True
        #customize board dimensions and cell sized based on resolution and requested board size
        self.width = board_size[0]
        self.height = board_size[1]
        #all possible block colors
        self.colors = helpers.create_colors()
        self.box_size = resolution[0] / self.width
        self.board = [[0 for _ in range(0, self.width)] for _ in range(0, self.height)]
        self.y_pos = 0
        self.x_pos = 0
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
                        helpers.fall_tick(self)
                        self.last_x_pos = self.x_pos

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
            self.line_count()
        self.last_x_pos = self.x_pos
        self.last_block = self.mock_array
        
    def line_count(self):
        row_count = 0
        clear_rows = False
        for row in range(self.height):
            column_count = 0
            for column in range(self.width):
                if self.board[row][column] != 0 and row < self.height -1:
                    column_count += 1

                    if column_count == self.width and row < self.height:
                        for column_ in range(self.width):
                            self.board[row][column_] = 0

                if column_count == self.width:
                    row_count += 1
                    clear_rows = True

        print(row_count)
        if clear_rows:
            for line in range(row_count):
                total_rows = self.height - 1
                reverse_board = []
                updated_board = []
                #reverses board
                for row in range(self.height):
                    reverse_board.insert(0, list(self.board[row]))

                #moves lines down
                for row in range(1, self.height):
                    if all(cell == 0 for cell in reverse_board[row]):
                        for r in range(row, len(reverse_board) - 1):
                            reverse_board[r] = list(reverse_board[r + 1])
                        #reverse_board[-1] = [0 for _ in range(self.width)]


            #updates main board
                for row in range(self.height):
                    updated_board.insert(0, reverse_board[row])
                self.board = updated_board
            





    
        

def main():
    pass

if __name__ == '__main__':
    main()
        