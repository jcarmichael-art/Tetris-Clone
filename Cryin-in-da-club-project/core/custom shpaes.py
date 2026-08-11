import pygame,random,sys,json,sqlite3
import  board as board
import helpers as helpers
from pathlib import Path




width, height = 600, 600
board_color = (87, 61, 122)
full_canvas = pygame.Rect(0, 0, width, height)

rows, cols = 8, 8
cell_width = width // cols
cell_height = height // rows




pygame.init()
pygame.font.init()
window = pygame.display.set_mode((width, height))
window.fill(board_color)
pygame.display.update()
pygame.display.set_caption('custom block maker name') #not name just placeholder till come up with somthing


pygame.mixer.init()
playlist = ['track1.wav']


def save_shape_db(grid,name= 'custom_shape'):
    conn = sqlite3.connect('shapes.db')
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS shapes(
            id  INTEGER,PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            color TEXT
            sequence TEXT
        )
    ''')
    cur.execute(
        'INSERT INTO shapes(name,grid) VALUES(?,?)',
        (name,json.dumps(grid))
    )
    conn.commit()
    conn.close()
    
    
def load_shape_db(shape_id):
    conn = sqlite3.connect('shapes.db')
    cur = conn.cursor()
    cur.execute('SELECT grid FROM shapes ORDER BY id DESC LIMIT 1')
    row = cur.fetchone()
    conn.close()
    return json.loads(row[0]) if row else None


def save_block(window, full_canvas):
    grid = []
    for y in range(full_canvas.height):
        row = []
        for x in range(full_canvas.width):
        # Get color at absolute screen coordinate (rect.x + x, rect.y + y)\
            for x in range(full_canvas.height):
                color = window.get_at((full_canvas.x + x, full_canvas.y + y))
                # Compare RGB values (ignoring alpha if present)
                if color[:3] == board_color:
                    row.append(1)
                else:
                    row.append(0)
            grid.append(row)
    return grid




def run_shape_maker(window):
    saved_cell = set()
    running = True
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

            
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    if event.key == pygame.K_RETURN:
                        grid = save_block(window, full_canvas)
                        save_shape_db(grid)
                        running = False
                        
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
                    print(f'Saved cell')
            
            
        back_rect = pygame.Rect(10,10,80,30)
        pygame.draw.rect(window, (100,100,100), back_rect)
        
        
        if event.type == pygame.MOUSEBUTTONDOWN and back_rect.collidepoint(event.pos):
            running = False
                           
        window.fill(board_color)
        for r in range(rows):
            for c in range(cols):
                rect = pygame.Rect(c * cell_width, r * cell_height, cell_width, cell_height)
                

                if (r, c) in saved_cell:
                    pygame.draw.rect(window, (128, 0, 128), rect)
                else:
                    pygame.draw.rect(window, (0, 0, 0), rect)
                    
                pygame.draw.rect(window, (200, 200, 200), rect, 1)
                

        font = pygame.font.SysFont(None,24)
        info = font.render('ENTER: Save   ESC: Back to Menu', True, (255, 255, 255))
        window.blit(info, (10,height - 30))
        pygame.display.flip()
        
run_shape_maker(window)
    