import pygame
import random
import sys

pygame.init()
FIELDS = [
    'ones','twos','threes','fours','fives','sixes',
    'three_kind','four_kind','full_house','small_street',
    'large_street','kniffel','chance'
]

class ScoreCard:
    def __init__(self):
        self.data = {f: None for f in FIELDS}

    def total(self):
        return sum(v for v in self.data.values() if v)

    def free(self,f): return self.data[f] is None