from pico2d import *

open_canvas()

grass = load_image('grass.png')
boy = load_image('character.png')

def move_rectangle():
    print("Moving rectangle")
    pass


def move_triangle():
    print("Moving triangle")
    pass


def move_circle():
    print("Moving circle")
    clear_canvas_now()
    boy.draw_now(400, 90)
    delay(0.1)
    pass


while True:
    move_circle()
    move_rectangle()
    move_triangle()

    #break


close_canvas()
