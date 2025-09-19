from pico2d import *
import math

open_canvas()

grass = load_image('grass.png')
boy = load_image('character.png')

def draw_boy_and_grass(x: float, y: float):
    clear_canvas_now()
    boy.draw_now(x, y)
    grass.draw_now(400, 30)
    delay(0.05)

def move_rectangle():
    # 아래로 이동
    for x in range(50, 750, 5):
        draw_boy_and_grass(x, 90)
    # 오른쪽으로 이동
    for y in range(90, 550, 5):
        draw_boy_and_grass(750, y)
    # 위로 이동
    for x in range(750, 50, -5):
        draw_boy_and_grass(x, 550)
    # 왼쪽으로 이동
    for y in range(550, 90, -5):
        draw_boy_and_grass(50, y)

def move_triangle():
    # 삼각형 밑변
    for x in range(50, 750, 5):
        draw_boy_and_grass(x, 90)
    # 오른쪽 변 (오른쪽 위로)
    y = 90
    for x in range(750, 400, -5):
        y += 5
        draw_boy_and_grass(x, y)
    # 왼쪽 변 (왼쪽 아래로)
    y = 440
    for x in range(400, 50, -5):
        y -= 5
        draw_boy_and_grass(x, y)

def move_circle():
    r = 200
    for deg in range(0, 360, 2):
        x = r * math.cos(math.radians(deg)) + 400
        y = r * math.sin(math.radians(deg)) + 300
        draw_boy_and_grass(x, y)

while True:
    move_rectangle()
    move_triangle()
    move_circle()

close_canvas()

