import pytest,game_runner, board, helpers


def test_translator():
    '''tests that the translator is correctly building a block'''
    width = 10
    height = 20
    board_size = (width + 2, height + 4)
    game_board = board.Board(board_size)

    assert len(game_board.mock_array) == 3
    assert len(game_board.mock_array[0]) == 3    
    
def test_piece_finder():
    '''tests the sql pull to see if it meets minimum requirments'''
    numbers = helpers.piece_finder()
    #test if block meets minimum requirements in cases of missing data
    assert len(numbers) in range(1,10)

def test_colors():
    '''tests that colors are as expected'''
    width = 10
    height = 20
    board_size = (width + 2, height + 4)
    game_board = board.Board(board_size)

    black = (0, 0, 0)
    cyan = (0, 240, 240)
    blue = 0, 0, 240
    orange = (221, 164, 34)
    yellow = (241, 239, 47)
    green = (138, 234, 40)
    purple = (136, 44, 237)
    red = (207, 54, 22)
    bottom = (47,79,79)
    assert black == game_board.colors[0]
    assert cyan == game_board.colors[1]
    assert blue == game_board.colors[2]
    assert orange == game_board.colors[3]
    assert yellow == game_board.colors[4]
    assert green == game_board.colors[5]
    assert purple == game_board.colors[6]
    assert red == game_board.colors[7]
    assert bottom == game_board.colors[8]


def test_x_movement():
    '''verifies if x movement is correctly updating the x_pos offset'''
    width = 10
    height = 20
    board_size = (width + 2, height + 4)
    game_board = board.Board(board_size)

    game_board.mock_array = [[1,0,0],
                             [0,0,0],
                             [0,0,0]]
    game_board.move_x(0)
    assert game_board.board[game_board.y_pos][game_board.x_pos] == 1
    game_board.move_x(1)
    assert game_board.board[game_board.y_pos][game_board.x_pos] == 1
    game_board.move_x(-1)
    assert game_board.board[game_board.y_pos][game_board.x_pos] == 1

def test_fall():
    '''verifies if the fall movement is updating y_pos offset'''
    width = 10
    height = 20
    board_size = (width + 2, height + 4)
    game_board = board.Board(board_size)
    game_board.mock_array = [[1,0,0],
                             [0,0,0],
                             [0,0,0]]

    game_board.fall()
    assert game_board.board[game_board.y_pos][game_board.x_pos] == 1
    

    

#def test_save_block(): 
#    board_color = (87, 61, 122)
#    width, height = 600, 600
#    full_canvas = pygame.Rect(0, 0, width, height)
#    window = pygame.display.set_mode((width, height))
#    window.fill(board_color)
#    x = cs.save_block((width,height),full_canvas ) 
#    assert x == int
if __name__ == '__main__':
    pytest.main()
        
