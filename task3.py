import pygame as pg
import random

FPS = 60
WIDTH, HEIGHT = 600, 500
MINT = (230, 254, 212)
ORANGE = (255, 150, 100)
color_Mgb = (0, 0, 0)
pg.init()
screen = pg.display.set_mode((WIDTH, HEIGHT))
pg.display.set_caption("Игра")
clock = pg.time.Clock()

# до начала игрового цикла отображаем объекты:
# координаты центра круга
x, y = WIDTH / 2, HEIGHT / 2  # координаты центра круга
r = 30  # радиус круга
pg.draw.circle(screen,color_Mgb, (x, y), r)  # рисуем круг
pg.display.update()  # обновляем окно
cnt = 0

flag_play = True
while flag_play:
    clock.tick(FPS)
    cnt += 1

    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            flag_play = False
            break
    if not flag_play:
        break

    # изменение состояний объектов:
    keys = pg.key.get_pressed()
    if keys[pg.K_LEFT]:
        x -= 3
    if keys[pg.K_RIGHT]:
        x += 3
    if keys[pg.K_UP]:
        y -= 3
    if keys[pg.K_DOWN]:
        y += 3

    if x >= WIDTH - r:
        x = WIDTH - r
    if x <= 0 + r:
        x = 0 + r
    if y >= HEIGHT - r:
        y = HEIGHT - r
    if y <= 0 + r:
        y = 0 + r

    if keys[pg.K_SPACE] and cnt >=15:
        M = random.randint(0, 255)
        g = random.randint(0, 255)
        b = random.randint(0, 255)
        color_Mgb = (M, g, b)
        cnt = 0


    screen.fill(MINT)  # заливаем фон, стирая предыдущий круг
    pg.draw.circle(screen, color_Mgb, (x, y), r)  # рисуем новый, сдвинутый круг

    pg.display.update()  # обновляем окно
