import jake.helpers as jk
from jake.jacob import shape_block as sb

def test_translator():
    block = jk.translator()
    info = block.reshape_random_block()
    assert len(info) == 3
    
def test_piece_finder():
    try:
        numbers = jk.piece_finder()
        assert len(numbers) == 8
    except:
        assert len(numbers) == 9
        
