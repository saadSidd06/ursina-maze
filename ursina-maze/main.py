from ursina import *
from ursina.prefabs.first_person_controller import *

def update():
    if held_keys["left shift"]:
        player.speed = sprint_speed
    else:
        player.speed = walk_speed

    if player.y < -10:
        player.position = Vec3(16.346006, -1.4901161e-7, 17.025672)
        maze.level += 1
        maze.model = "maze2"
        maze.scale = 20
        maze.collider = 'mesh'
        maze.texture = 'grass'

app = Ursina()

maze = Entity(model='maze', texture='brick', scale=0.6, collider='mesh')
maze.level = 1

player = FirstPersonController(position=Vec3(-33.47413, -1.6451058, -23.791975))
sprint_speed = 10
walk_speed = 5

def input(key):
    if key == 'escape':
        quit()

app.run()