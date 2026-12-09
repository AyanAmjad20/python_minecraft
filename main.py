from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina()

blocks = {
    "grass_block": load_texture("assets/textures/groundEarth.png"),
    "dirt_block": load_texture("assets/textures/groundMud.png"),
    "stone_block": load_texture("assets/textures/wallStone.png"),
    "bedrock_block": load_texture("assets/textures/stone07.png")
}

for x in range(10):
    for z in range(10):
        ground = Entity(model="assets/models/block_model",
                scale=(1,1,1),
                position=(x,1,z),
                texture=blocks.get("grass_block"),
                collider="box")

camera = FirstPersonController()

app.run()