import pygame
import random
import sys

pygame.init()

class Dice:
    def __init__(self, x, y, size=60):
        self.value = 1
        self.size = size
        self.position_x = x
        self.position_y = y
        self.kept = False

        # Animation state
        self.animating = False
        self.anim_frames = 0
        self.anim_duration = 20  # frames

    def start_animation(self):
        if not self.kept:
            self.animating = True
            self.anim_frames = 0

    def update_animation(self):
        if self.animating:
            self.anim_frames += 1
            # während Animation zufällige Werte anzeigen
            self.value = random.randint(1, 6)

            if self.anim_frames >= self.anim_duration:
                self.animating = False
                self.value = random.randint(1, 6)

    def roll_dice(self):
        if not self.kept:
            self.start_animation()

    def draw(self, screen):
        rect = pygame.Rect(self.position_x, self.position_y, self.size, self.size)

        # Farbe je nach Zustand
        if self.animating:
            color = (255, 255, 150)  # gelb = animiert
        elif self.kept:
            color = (200, 255, 200)
        else:
            color = (255, 255, 255)

        pygame.draw.rect(screen, color, rect)
        pygame.draw.rect(screen, (0,0,0), rect, 2)

        font = pygame.font.SysFont(None, 36)
        text = font.render(str(self.value), True, (0,0,0))
        screen.blit(text, (self.position_x+20, self.position_y+15))