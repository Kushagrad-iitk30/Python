'''1)what is git and why do you need to know it??
   ANSWER-it is one of the largest and most used version control system in the world
   now what is version control system?? it is something which tracks and control the changes which
   youve made to a file thorughout its lifetime into oyur system.'''
'''2)Some terminologies ---
    a)wokring direcotry-- where you make changes to yuor file
    b)staging area of index-- where you prepare or make changes before commiting them bascially like a draft space.
    c)Local repository-- like the project history stored on my comp, includes all the commits and branches and its more of a personal version
    d)Remote repository--version of my project hosted on internet or a network-- allows multiple people to collabarate by
    pushing through and plulling through a shared resource.
    e)Branches -- are parallel version of your project and allow you to work on different features and fixes independtly without affecting the main project.
    f)a pull request -- a way to prpose changes to one branch or another often used in team collabrations
    g)Merging--process of integrating changes into one branch to another
    
    mkdir git-practice -- to create a new folder
    cd git-practice -- to go into the folder that you just created
    code. --- open the folder into the code editor'''

'''git vs github??
git is a software that runs locally on ur comp and does not require internet?
and now what is github?-- hosts ur git projects in a cloud ie online -- so once you are done with your projects -- you can upload itn online'''

import pygame
import numpy as np
import math
import random

pygame.init()

WIDTH, HEIGHT = 1100, 750
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("THE COSMIC UNIVERSE")

clock = pygame.time.Clock()

BLACK = (3, 2, 15)
CENTER = (WIDTH // 2, HEIGHT // 2)

# Galaxy configuration
PARTICLES = 3500
galaxy = []

for i in range(PARTICLES):

    arm = random.randint(0, 4)

    radius = random.uniform(20, 350)

    angle = (
        arm * (2 * math.pi / 5)
        + radius * 0.012
        + random.uniform(-0.35, 0.35)
    )

    x = radius * math.cos(angle)
    y = radius * math.sin(angle)

    color = random.choice([
        (160, 100, 255),
        (100, 150, 255),
        (255, 120, 220),
        (180, 180, 255),
        (255, 255, 255)
    ])

    size = random.choice([1, 1, 1, 2])

    galaxy.append([x, y, color, size])


# Background stars
stars = []

for _ in range(250):
    stars.append([
        random.randint(0, WIDTH),
        random.randint(0, HEIGHT),
        random.randint(1, 2),
        random.uniform(0.5, 2)
    ])


angle = 0
running = True

font = pygame.font.SysFont("Arial", 18)

while running:

    screen.fill(BLACK)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    # Background stars
    for star in stars:

        x, y, size, speed = star

        brightness = random.randint(100, 255)

        pygame.draw.circle(
            screen,
            (brightness, brightness, brightness),
            (x, y),
            size
        )

    # Galaxy rotation
    angle += 0.002

    cos_a = math.cos(angle)
    sin_a = math.sin(angle)

    mouse_x, mouse_y = pygame.mouse.get_pos()

    for particle in galaxy:

        x, y, color, size = particle

        # Rotation
        rx = x * cos_a - y * sin_a
        ry = x * sin_a + y * cos_a

        # Perspective
        px = int(CENTER[0] + rx)
        py = int(CENTER[1] + ry)

        # Mouse interaction
        distance = math.sqrt(
            (px - mouse_x)**2 +
            (py - mouse_y)**2
        )

        if distance < 120:
            px += int((px - mouse_x) * 0.08)
            py += int((py - mouse_y) * 0.08)

        if 0 <= px < WIDTH and 0 <= py < HEIGHT:

            pygame.draw.circle(
                screen,
                color,
                (px, py),
                size
            )

    # Central glowing black hole
    for radius in range(55, 5, -5):

        alpha = radius / 55

        color = (
            int(100 * alpha),
            int(30 * alpha),
            int(255 * alpha)
        )

        pygame.draw.circle(
            screen,
            color,
            CENTER,
            radius
        )

    pygame.draw.circle(
        screen,
        (0, 0, 0),
        CENTER,
        13
    )

    # Title
    title = font.render(
        "THE COSMIC UNIVERSE",
        True,
        (190, 150, 255)
    )

    screen.blit(title, (25, 25))

    subtitle = font.render(
        "3500 PARTICLES | INFINITE POSSIBILITIES",
        True,
        (130, 130, 180)
    )

    screen.blit(subtitle, (25, 50))

    pygame.display.flip()

    clock.tick(60)

pygame.quit()