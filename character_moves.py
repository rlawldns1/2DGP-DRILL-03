from pico2d import *

open_canvas()

grass = load_image('grass.png')
boy = load_image('character.png')


def move_top():
    print('Moving top')
    for x in range(750,0, -5):
        draw_boy_and_grass(x, 550)
    pass


def move_right():
    print('Moving right')
    for y in range(60,550, 5):
        draw_boy_and_grass(750,y)
    pass


def move_bottom():
    print('Moving bottom')
    for x in range(0,750, 5):
        draw_boy_and_grass(x,90)
    pass


def move_left():
    print('Moving left')
    for y in range(550,60, -5):
        draw_boy_and_grass(50,y)
    pass


def move_rectangle():
    print("Moving rectangle")
    move_bottom()
    move_right()
    move_top()
    move_left()    
    pass


def move_triangle_base():
    for x in range(50,750, 5):
        draw_boy_and_grass(x,90)
    pass


def move_triangle_left():
    y = 440
    for x in range(400, 50, -5):
        y = y - 5
        draw_boy_and_grass(x,y)
    pass


def move_triangle_right():
    y = 90
    for x in range(750, 400, -5):
        y = y + 5
        draw_boy_and_grass(x, y)
    pass


def move_triangle():
    print("Moving triangle")
    move_triangle_base()
    move_triangle_right()
    move_triangle_left()
    pass


def move_circle():
    print("Moving circle")
    r = 200
    for deg in range(0, 360):
        x = r*math.cos(math.radians(deg)) + 400
        y = r*math.sin(math.radians(deg)) + 300
        draw_boy_and_grass(x, y)
    pass


def draw_boy_and_grass(x: float, y: float):
    clear_canvas_now()
    boy.draw_now(x, y)
    grass.draw_now(400, 30)
    delay(0.1)


while True:
    move_rectangle()
    move_triangle()
    move_circle()
    break


close_canvas()
