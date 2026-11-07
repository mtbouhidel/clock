import pygame as pg
import sys
from datetime import datetime
from math import tau, cos, sin
from cts import *

# display
pg.init()
screen = pg.display.set_mode(SCREEN_SIZE)
pg.display.set_caption("clock")

# font
pg.font.init() 
my_font = pg.font.SysFont('Comic Sans MS', FONT_SIZE)

# clock
clock = pg.time.Clock() 


def background_maker():
    background = pg.surface.Surface(SCREEN_SIZE)
    background.fill("white")

    # border
    pg.draw.circle(background, "black", CENTER, RADIUS * 1.04, 2)

    # markers
    for i in range(60):
        if i%5 == 0:
            # hour numbers
            hour_number = my_font.render(str(int(i / 5 + (12 * (not i)))), 0, "black")
            rect = hour_number.get_rect()
            background.blit(hour_number, (CENTER[0] + (RADIUS * 0.8) * sin((i / 60) * tau) - rect.centerx, 
                                          CENTER[1] - (RADIUS * 0.8) * cos((i / 60) * tau) - rect.centery))
        
        # lines
        start = (CENTER[0] + RADIUS * sin((i / 60) * tau), 
                 CENTER[1] - RADIUS * cos((i / 60) * tau)) 
        end = (CENTER[0] + (RADIUS * 0.98 * (1 - (i%5 == 0) * 0.02 )) * sin((i / 60) * tau), 
               CENTER[1] - (RADIUS * 0.98 * (1 - (i%5 == 0) * 0.02 )) * cos((i / 60) * tau))
        pg.draw.line(background, "black", start, end, (i%5 == 0) * 4 + 1)

    return background


def draw_hands(h, m, s, ms):
    # hours hand
    pg.draw.line(screen, 'red' , CENTER, (CENTER[0] + HOURS_HAND * (sin(((h + (m / 60)) / 12) * tau)), 
                                          CENTER[1] - HOURS_HAND * (cos(((h + (m / 60)) / 12) * tau))), 6)
    # minutes hand
    pg.draw.line(screen, 'red' , CENTER, (CENTER[0] + MINUTES_HAND * (sin(((m + (s / 60)) / 60) * tau)), 
                                          CENTER[1] - MINUTES_HAND * (cos(((m + (s / 60)) / 60) * tau))), 3)
    # seconds hand
    pg.draw.line(screen, 'red' , CENTER, (CENTER[0] + SECOND_HAND * (sin(((s + (ms / 1000)) / 60) * tau)), 
                                          CENTER[1] - SECOND_HAND * (cos(((s + (ms / 1000)) / 60) * tau))))


def main():
    background = background_maker()
    while True: 
        for event in pg.event.get():
            # checking for quit event
            if event.type == pg.QUIT:
                pg.quit()
                sys.exit()

        # getting real time
        time = datetime.now()

        # drawing backround and hands
        screen.fill("white")
        screen.blit(background, (0, 0))
        draw_hands(time.hour, time.minute, time.second, time.microsecond/1000)

        # fliping
        pg.display.flip() 
        clock.tick(FPS)


if __name__ == "__main__":
    main()
    