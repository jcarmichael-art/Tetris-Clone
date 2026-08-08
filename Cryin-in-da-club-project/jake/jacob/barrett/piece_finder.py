# script selects random block from database
# I definitley know how this works kind of sort of

def piece_finder():
    import sqlite3 

    conn = sqlite3.connect('pieces.db')
    cursor = conn.cursor()

    # our mighty block is choses
    cursor.execute("SELECT sequence FROM pieces ORDER BY random() LIMIT 1")
    random_block = cursor.fetchone()
    conn.close()
    new_block = random_block[0]

    return new_block
print(piece_finder())

