from pico2d import *

open_canvas()

boy = load_image('guy_walk.png')
# 1,790 x 1,190
# 298 x 297

walk_right_frame_rects = [
    # (x, y, w, h)
    (10, 300, 180, 260),
    (330, 300, 170, 265),
    (650, 300, 160, 270),
    (960, 300, 175, 260),
    (1280, 300, 165, 265),
    (1600, 300, 172, 268),
]

walk_left_frame_rects = [
    # (x, y, w, h)
    (10, 0, 180, 260),
    (310, 0, 170, 265),
    (630, 0, 160, 270),
    (980, 0, 175, 260),
    (1280, 0, 165, 265),
    (1600, 0, 172, 268),
]

walk_up_frame_rects = [
    # (x, y, w, h)
    (0, 600, 170, 260),
    (330, 600, 180, 265),
    (650, 600, 160, 270),
    (980, 600, 175, 260),
    (1280, 600, 180, 265),
    (1600, 600, 180, 268),
]

walk_down_frame_rects = [
    # (x, y, w, h)
    (0, 920, 170, 260),
    (330, 920, 180, 265),
    (650, 920, 160, 270),
    (960, 920, 175, 260),
    (1280, 920, 180, 265),
    (1620, 920, 180, 268),
]

def walk_right():
    right_frame = 0
    for i in range(5):
        for j in range(6):
            clear_canvas()
            fx, fy, fw, fh = walk_right_frame_rects[right_frame]
            boy.clip_draw(fx, fy, fw, fh, 400, 300, fw * 2, fh * 2)
            update_canvas()
            right_frame = (right_frame + 1) % 6
            delay(0.25)
    pass


def walk_left():
    left_frame = 0
    for i in range(5):
        for j in range(6):
            clear_canvas()
            fx, fy, fw, fh = walk_left_frame_rects[left_frame]
            boy.clip_draw(fx, fy, fw, fh, 400, 350, fw * 2, fh * 2)
            update_canvas()
            left_frame = (left_frame + 1) % 6
            delay(0.25)
    pass


def walk_up():
    up_frame = 0
    for i in range(5):
        for j in range(6):
            clear_canvas()
            fx, fy, fw, fh = walk_up_frame_rects[up_frame]
            boy.clip_draw(fx, fy, fw, fh, 400, 280, fw * 2, fh * 2)
            update_canvas()
            up_frame = (up_frame + 1) % 6
            delay(0.25)
    pass


def walk_down():
    down_frame = 0
    for i in range(5):
        for j in range(6):
            clear_canvas()
            fx, fy, fw, fh = walk_down_frame_rects[down_frame]
            boy.clip_draw(fx, fy, fw, fh, 400, 280, fw * 2, fh * 2)
            update_canvas()
            down_frame = (down_frame + 1) % 6
            delay(0.5)
    pass


while True:
    # walk_right(), delay(1)
    # walk_left(), delay(1)
    # walk_up(), delay(1)
    walk_down(), delay(1)
