from jake.helpers import translator

def test_shape():
    block = translator()
    info = block.reshape_random_block()
    assert len(info) == 3