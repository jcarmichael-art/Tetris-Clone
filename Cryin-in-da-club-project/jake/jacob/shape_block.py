from barrett import piece_finder as pf
import numpy as np
import pygame
import random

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



###################################################################

#will need (if event.type == SONG_END_EVENT:) in main game loop to load/play next song
#aslo will need pygame.event.get() in game loop

pygame.init()
pygame.mixer.init()
playlist = [] #<- music mp3 or whatever


def random_songz(playlist):
    '''checks if music is playing and if not it picks  random song and plays it'''
    
    if pygame.mixer.music.get_busy(): #get_busy will return false if no music
        random_song = random.choice(playlist)
        try:
            pygame.mixer.music.load(playlist)
            pygame.mixer.music.play()
        except pygame.error as error:
            print(f'{random_song} could not be loaded ERROR: {error}') #error is just telling error type
