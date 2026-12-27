import pygame
import random

pygame.init()

SPRITE_COLOR_CHANGE_EVENT = pygame.USEREVENT +1
BACKGROUND_COLOR_CHANGE_EVENT = pygame.USEREVENT +2

#bg colors
Blue = pygame.color('blue')
LightBlue = pygame.color('lightblue')
DarkBlue = pygame.color('darkblue')

#sprite colors
Red = pygame.color('red')
DarkGreen = pygame.color('darkgreen')
Yellow = pygame.color('yellow')
Violet = pygame.color('violet')

def __init__(self, color, height, width):
    super().__init__()
    self.image = pygame.Surface([width, height])
    self.image.fill(color)
    self.rect = self.image.get_rect()
    self.velocity = [random.choice([-1, 1]), random.choice([-1, 1])]

def update(self):
    self.rect.move_ip(self.velocity)
    boundary_hit = False
    if self.rect.left <= 0 or self.rect.right >= 500:
        self.velocity[0] =- self.velocity[0]
        boundary_hit = True
    if self.rect.top <= 0 or self.rect.bottom >= 400:
        self.velocity[1]
