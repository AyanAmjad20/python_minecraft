from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
from perlin_noise import PerlinNoise
import random

app = Ursina()
player = FirstPersonController()

noise = PerlinNoise(octaves=3, seed=random.randint(1,1000))


blocks = {
    "grass_block": load_texture("assets/textures/groundEarth.png"),
    "dirt_block": load_texture("assets/textures/groundMud.png"),
    "stone_block": load_texture("assets/textures/wallStone.png"),
    "bedrock_block": load_texture("assets/textures/stone07.png")
}

selected_block = "grass_block"
class Block(Entity):
    def __init__(self, position, block_type):
        super().__init__(
            position=position,
            model="assets/models/block_model",
            texture=blocks.get(block_type),
            collider="box"
        )
        self.block_type = block_type

min_height = -5
for x in range(-10,10):
    for z in range(-10,10):
        height = noise([x * 0.02, z * 0.02])
        height = math.floor(height * 7.5)
        for y in range(height,min_height - 1, -1):
            if y == min_height:
                block = Block((x,y + min_height,z), "bedrock_block")
            elif y == height:
                block = Block((x,y + min_height,z), "grass_block")
            elif height - y > 2:
                block = Block((x,y + min_height,z), "stone_block")
            else:
                block = Block((x,y + min_height,z), "dirt_block")


block_in_hand = Entity(
    parent=camera,
    model="assets/models/block_model",
    scale=0.2,
    texture=blocks.get(selected_block),
    position=(0.35,-0.25,0.5),
    rotation=(-15,-30,-5)
)

def input(key):
    global selected_block
    if key == "right mouse down":
        hit_info = raycast(camera.world_position, camera.forward, distance = 10, ignore=[player])
        if hit_info.hit:
            block = Block(hit_info.entity.position + hit_info.normal, selected_block)
    elif key == "left mouse down":
        hit_info = raycast(camera.world_position, camera.forward, distance = 10)
        if hit_info.hit:
            if hit_info.entity.block_type != "bedrock_block":
                destroy(hit_info.entity)

    if key == "1":
        selected_block = "grass_block"
    elif key == "2":
        selected_block = "dirt_block"
    elif key == "3":
        selected_block = "stone_block"
    elif key == "4":
        selected_block = "bedrock_block"

def update():
    block_in_hand.texture=blocks.get(selected_block)
app.run()