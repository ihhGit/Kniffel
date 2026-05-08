import pygame
import random
import sys
from settings import WIN, FONT, BIG, DARK, WHITE, GREEN, GRAY, HOVER, ACCENT
from cup import Dice

pygame.init()
class Dice:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 60, 60)
        self.value = 1
        self.kept = False
        self.anim = 0

    def roll(self):
        if not self.kept:
            self.anim = 15

    def update(self):
        if self.anim > 0:
            self.value = random.randint(1,6)
            self.anim -= 1

    def draw(self):
        color = (255,220,120) if self.anim else (180,255,180 if self.kept else 255)
        pygame.draw.rect(WIN, color, self.rect, border_radius=10)
        pygame.draw.rect(WIN, DARK, self.rect, 2, border_radius=10)
        txt = BIG.render(str(self.value), True, DARK)
        WIN.blit(txt, (self.rect.x+18, self.rect.y+10))