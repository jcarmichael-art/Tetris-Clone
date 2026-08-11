
import sqlite3

#connection to database
conn = sqlite3.connect('pieces.db')
cursor = conn.cursor()

# table for high scores
# will be here in script in case we accidently nuke the database
cursor.execute('''CREATE TABLE IF NOT EXISTS scores (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    score INT NOT NULL
    )''')

conn.close()

def pull_scores():
    #connect to database
    conn = sqlite3.connect('pieces.db')
    cursor = conn.cursor()
    #query
    cursor.execute('SELECT name, score FROM scores ORDER BY score DESC LIMIT 3')
    scores = cursor.fetchone()
    
    return(scores)



def add_score(name, score):
    conn = sqlite3.connect('pieces.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO scores (name, score) VALUES (?, ?)', (name, score))
    conn.commit()
    conn.close

#add_score('jake', 10)

query = pull_scores()
print(query)

