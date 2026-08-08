from barrett import piece_finder as pf
import numpy as np

#class translator1:
#    def __init__(self):
#        self.rand_block_string = pf.piece_finder()
#        self.new_block = [[],[],[]]
#        self.sim_rand_string = '101101101'
#
#    def translate(self):
#        count = 0
#        for character in self.sim_rand_string:
#            if count in range(0,3):
#                self.new_block[0].append(character)
#                count += 1
#
#            elif count in range(3,6):
#                self.new_block[1].append(character)
#                count += 1
#            elif count in range(6,10):
#                self.new_block[2].append(character)
#                count += 1
#        return self.new_block


class translator:
    def __init__(self):
        self.random_block = pf.piece_finder()
        
    def reshape_random_block(self):
        sequence = str(self.random_block).zfill(9) #accesses row and column from piece_finder and makes into str, only 1 row and 1 column 
        digits = [int(d) for d in sequence] #loops through each item in sequence, converts each item into an integer using int(), and builds a new list of thoese ints
        block_shape = np.array(digits, dtype=int).reshape(3, 3) #makes digit into a int and makes it into 3 rows and 3 columns 
        return(block_shape)
    

block = translator()
print(block.reshape_random_block())

