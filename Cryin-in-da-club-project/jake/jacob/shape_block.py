from barrett import piece_finder as pf
import numpy as np


class translator:
    def __init__(self):
        self.random_block = pf.piece_finder()
        
    def reshape_random_block(self):
        sequence = str(self.random_block).zfill(9) 
        digits = [int(d) for d in sequence]
        block_shape = np.array(digits, dtype=int).reshape(3, 3)
        return(block_shape)
    

block = translator()
print(block.reshape_random_block())

