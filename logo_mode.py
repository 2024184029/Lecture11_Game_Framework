from pico2d import *
import game_framework
import title_mode

from play_mode import running

image = None
logo_start_time = 0.0

def pause():
    pass

def resume():
    pass

def init():
    global image, logo_start_time

    image = load_image('tuk_credit.png')
    logo_start_time = get_time()

def finish():
    global image
    del image # 메모리 소멸

def update():
    global logo_start_time

    # 로고 모드가 2초동안 지속되도록 한다
    if get_time() - logo_start_time >= 2.0:
        game_framework.change_mode(title_mode)

def draw():
    clear_canvas()
    image.draw(400, 300)
    update_canvas()

def handle_events():
    # flush events
    events = get_events()

