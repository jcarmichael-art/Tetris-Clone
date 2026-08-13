
import sqlite3
from pathlib import Path

#build path
script_dir = Path(__file__).resolve().parent
database_path = script_dir / 'pieces.db'

#connection to database
conn = sqlite3.connect(database_path)
cursor = conn.cursor()

# table for high scores
# will be here in script in case we accidently nuke the database
cursor.execute('CREATE TABLE IF NOT EXISTS scores (id INTEGER PRIMARY KEY, score INT(9))')

conn.close()

def pull_scores():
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
    #build path
    script_dir = Path(__file__).resolve().parent
    database_path = script_dir / 'pieces.db'

    conn = sqlite3.connect(database_path)
    cursor = conn.cursor()
    cursor.execute('INSERT INTO scores (score) VALUES (?)', (score,))
    conn.commit()
    conn.close


