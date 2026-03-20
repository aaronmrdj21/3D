import os
os.environ["PANDA_FORCE_FIXED_FUNCTION"] = "1"
from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
app = Ursina()
player = FirstPersonController()
sky = Sky()

boxes = []
for z in range(20):
    for x in range(20):
        box = Button(color=color.white, model='cube', position=(x,0,z), texture='grass.png', parent=scene, origin_y=0.5)
        boxes.append(box)

app.run()