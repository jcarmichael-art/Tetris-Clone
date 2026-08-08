import os
from barrett import piece_finder as pf
import numpy as np

#os.chdir(os.path.join(os.path.dirname(__file__), '..', 'barrett'))
class translator1:
    def __init__(self):
        self.rand_block_string = pf.piece_finder()
        self.new_block = [[],[],[]]
        self.sim_rand_string = '101101101'

    def translate(self):
        count = 0
        for character in self.sim_rand_string:
            if count in range(0,3):
                self.new_block[0].append(character)
                count += 1

            elif count in range(3,6):
                self.new_block[1].append(character)
                count += 1
            elif count in range(6,10):
                self.new_block[2].append(character)
                count += 1
        return self.new_block




class translator:
    def __init__(self, random_block):
        self.random_block = random_block
        
    def reshape_random_block(self):
        random_block = pf.piece_finder() #grabs random piece
        sequence = str(random_block[0][0]) #accesses row from piece_finder and makes into str 
        digits = [int(d) for d in sequence] #loops through each item in sequence, converts each item into an integer using int(), and builds a new list of thoese ints
        block_shape = np.array(digits, dtype=int).reshape(3, 3) #makes digit into a int and makes it into 3 rows and 3 columns 
        return(block_shape)
    
#random_block = pf.piece_finder()
#block = translator(random_block)
#print(block.reshape_random_block())
new_func = translator1()
print(new_func.translate())
#
#
#
#