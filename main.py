from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina()
player = FirstPersonController()

# TODO: Add functionality to place dirt, stone and bedrock
#       Add better terrain generation, so get dirt,stone to spawn under grass and have bedrock spawn at bottom of world
#       Show selected block icon

blocks = {
    "grass_block": load_texture("assets/textures/groundEarth.png"),
    "dirt_block": load_texture("assets/textures/groundMud.png"),
    "stone_block": load_texture("assets/textures/wallStone.png"),
    "bedrock_block": load_texture("assets/textures/stone07.png")
}

class Block(Entity):
    def __init__(self, position, block_type):
        super().__init__(
            position=position,
            model="assets/models/block_model",
            texture=blocks.get(block_type),
            collider="box"
        )
        self.block_type = block_type

for x in range(-10,10):
    for z in range(-10,10):
        block = Block((x,0,z), "grass_block")

def input(key):
    if key == "right mouse down":
        hit_info = raycast(camera.world_position, camera.forward, distance = 10)
        if hit_info.hit:
            block = Block(hit_info.entity.position + hit_info.normal, "grass_block")
    elif key == "left mouse down":
        hit_info = raycast(camera.world_position, camera.forward, distance = 10)
        if hit_info.hit:
            destroy(hit_info.entity)
app.run()