from ursina import *
from blocks import blocks

class Block(Entity):
    def __init__(self, position, block_type):
        super().__init__(
            position=position,
            model="assets/models/block_model",
            texture=blocks.get(block_type),
            collider="box"
        )
        self.block_type = block_type