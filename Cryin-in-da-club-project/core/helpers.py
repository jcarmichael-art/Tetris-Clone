import pygame, sys, sqlite3, numpy as np
from pathlib import Path


def pull_scores():
    '''pulls the highest score out of the pieces database'''
    #build path
    script_dir = Path(__file__).resolve().parent
    database_path = script_dir / 'pieces.db'

    #connect to database
    conn = sqlite3.connect(database_path)
    cursor = conn.cursor()
    #query
    cursor.execute('SELECT score FROM scores ORDER BY score DESC LIMIT 1')
    scores = cursor.fetchone()
    score = scores[0]
    
    return(score)


def add_score(score):
    '''add the players score after they lose'''
    #build path
    script_dir = Path(__file__).resolve().parent
    database_path = script_dir / 'pieces.db'

    conn = sqlite3.connect(database_path)
    cursor = conn.cursor()
    cursor.execute('INSERT INTO scores (score) VALUES (?)', (score,))
    conn.commit()
    conn.close


def draw_score(game_board, font, monitor, high_score):
    '''draws the latest score onto the screen'''

    #draw over existing score with a box
    box = pygame.Rect(game_board.width * 30, 0, 250, game_board.height * 30 / 2 + 50)
    pygame.draw.rect(monitor, game_board.colors[0], box)

    #this math keeps positioning consistent when game is scaled to a larger board    
    img = font.render(str(f'High Score\n{high_score}\n Your Score\n{game_board.score}'), True, game_board.colors[8])
    monitor.blit(img, (game_board.width * 30 + 30, (game_board.height * 30) / 2 / 2))


def line_clear(game_board):
    '''handles line clears'''
    #set vaiables
    score = 0
    row_count = 0
    clear_rows = False

    #count total complete rows and update flag if needed
    for row in range(game_board.height):
        if not all(cell == 0 for cell in game_board.board[row]) and row == 0:
            game_board.is_alive = False

        if all(cell != 0 for cell in game_board.board[row]) and row != game_board.height - 1:
            #clears row
            game_board.board[row] = [0 for column in range(len(game_board.board[row])) if column != 0 or column != game_board.width - 1]
            row_count += 1
            clear_rows = True

    if clear_rows:
        #move all lines down based on amount of rows that have been cleared
        for line in range(row_count):

            #modify score based on how many lines were cleared
            score += 100 * (row_count * 1.25)

            reverse_board = []
            updated_board = []

            #reverses board
            for row in range(game_board.height):
                reverse_board.insert(0, list(game_board.board[row]))

            #moves lines up
            for row in range(1, game_board.height):
                if all(cell == 0 for cell in reverse_board[row]):
                    for row_ in range(row, len(reverse_board) - 1):
                        reverse_board[row_] = list(reverse_board[row_ + 1])

            #undo reverse and update main board
            for row in range(game_board.height):
                updated_board.insert(0, reverse_board[row])
            game_board.board = updated_board
    #max score
    game_board.score =  min(game_board.score + score, 999999)



class translator:
    '''Converts a string of 9 into a 3x3 nested list to represent Notris block'''
    def __init__(self):
        self.random_block = piece_finder()
        
    def reshape_random_block(self):
        sequence = str(self.random_block).zfill(9) 
        digits = [int(d) for d in sequence]
        block_shape = np.array(digits, dtype=int).reshape(3, 3)
        return(block_shape)


def piece_finder():
    '''finds single random "sequence" string from the pieces table in the pieces database that represents a notris block in a 3x3 grid'''
    #build path
    script_dir = Path(__file__).resolve().parent
    database_path = script_dir / 'pieces.db'

    #connect databse
    conn = sqlite3.connect(database_path)
    cursor = conn.cursor()

    # our mighty block is chosen
    cursor.execute("SELECT sequence FROM pieces ORDER BY random() LIMIT 1")
    random_block = cursor.fetchone()
    conn.close()
    new_block = random_block[0]

    return new_block


def create_colors():
    '''Create all possible block colors for updating the monitor correctly'''
    black = (0, 0, 0)
    cyan = (0, 240, 240)
    blue = 0, 0, 240
    orange = (221, 164, 34)
    yellow = (241, 239, 47)
    green = (138, 234, 40)
    purple = (136, 44, 237)
    red = (207, 54, 22)
    bottom = (47,79,79)

    return black, cyan, blue, orange, yellow, green, purple, red, bottom


def clear_last_frame(self):
    '''clears last block from frame (typically used to prepare the board for moving a piece)'''
    for row in range(len(self.last_block)):
        for column in range(len(self.last_block)):
            if self.last_block[row][column] != 0:
                self.board[self.y_pos + row][self.last_x_pos + column] = 0


def redraw_frame(game_board):
    '''redraws the last x position of current block'''
    for row in range(len(game_board.mock_array)):
        for column in range(len(game_board.mock_array)):
            if game_board.mock_array[row][column] != 0:
                game_board.board[game_board.y_pos + row][game_board.last_x_pos + column] = game_board.mock_array[row][column]


def rotate(game_board):
    '''repositions the current blocks array to simulate rotation'''
    clear_last_frame(game_board)    

    #build a test block and see if it is valid before modifying the actual board
    can_rotate = True
    test_block = np.rot90(game_board.mock_array, k=-1)

    for row in range(len(test_block)):
        for column in range(len(test_block)):
            if test_block[row][column] != 0:
                try:
                    if game_board.board[game_board.y_pos + row][game_board.x_pos + column] != 0:
                        can_rotate = False
                        return
                except IndexError:
                    can_rotate = False
                    return
    if can_rotate:
        game_board.mock_array = test_block



def draw_frame(game_board):
    '''applys block movement'''
    for row in range(len(game_board.mock_array)):
        for column in range(len(game_board.mock_array)):
            if game_board.mock_array[row][column] != 0:
                game_board.board[game_board.y_pos + row][game_board.x_pos + column] = game_board.mock_array[row][column]



def screen_update(game_board, monitor):
    '''update board on screen'''
    #build bottom row
    for i in range(game_board.width):
        game_board.board[game_board.height - 1][i] = 8

    #iterate through board to modify screen
    for row in range(game_board.height):
        for column in range(game_board.width):
            if column == 0 and row != 0 or column == game_board.width - 1 and row != 0:
                game_board.board[row][column] = 8
  
            box = pygame.Rect(column * game_board.box_size + 1, row * game_board.box_size + 1, game_board.box_size - 2, game_board.box_size - 2)
            x_y_coord = game_board.board[row][column]    
            pygame.draw.rect(monitor, game_board.colors[x_y_coord], box)


def score_board(game_board):
    pass


def print_board(game_board):
    '''Print the current board state in console (helper funtion for testing)'''
    for row in range(game_board.height):
        for column in range(0, game_board.width):
            print(game_board.board[row][column], end = ' ')
        print()

