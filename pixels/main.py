import pygame
import random
import time

pygame.init()

GRID_W = 20
GRID_H = 20
SCALE = 30

FPS = 60
DROP_SPEED = 30 # pixels per second (smooth independent of FPS)
SPAWN_PROB = 0.05   # fewer raindrops

win = pygame.display.set_mode((GRID_W * SCALE, GRID_H * SCALE))
pygame.display.set_caption("Smooth 240 FPS Rain Matrix")
clock = pygame.time.Clock()

# Each drop: { "y": float, "tail": int }
drops = [None] * GRID_W

running = True
last_time = time.time()

while running:
    dt = time.time() - last_time  # seconds since last frame
    last_time = time.time()

    # Lock to 240 FPS
    clock.tick(FPS)

    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False

    # STEP 1 — Spawn or update drops
    for x in range(GRID_W):

        if drops[x] is None:
            if random.random() < SPAWN_PROB:
                drops[x] = {
                    "y": 0.0,
                    "tail": random.randint(1, 6)
                }

        else:
            # move drop smoothly with dt
            drops[x]["y"] += DROP_SPEED * dt

            # kill drop if tail passed screen
            if drops[x]["y"] - drops[x]["tail"] > GRID_H:
                drops[x] = None

    # STEP 2 — Draw
    win.fill((0, 0, 0))

    for x in range(GRID_W):
        if drops[x] is None:
            continue

        head_y = drops[x]["y"]
        tail_len = drops[x]["tail"]

        # draw head + fading tail
        for i in range(tail_len):
            y = int(head_y - i)

            if 0 <= y < GRID_H:
                brightness = 255 - (i * (255 // tail_len))
                color = (0, 0, brightness)

                pygame.draw.rect(
                    win,
                    color,
                    (x * SCALE, y * SCALE, SCALE, SCALE)
                )

    pygame.display.update()

pygame.quit()
