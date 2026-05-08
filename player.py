import pygame
import random
import sys

from score import ScoreCard

pygame.init()

class Player:
    def __init__(self,name):
        self.name=name
        self.rolls=3
        self.card=ScoreCard()