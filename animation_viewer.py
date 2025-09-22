from pico2d import *

open_canvas()

boy = load_image('guy_walk.png')
# 1,790 x 1,190
# 298 x 297

frame = 0
for x in range(0,800,10):
    clear_canvas()
    boy.clip_draw(frame*298,297,298,297,x+50,297,200,200)
    update_canvas()
    frame = (frame + 1) % 6
    delay(0.1)

close_canvas()