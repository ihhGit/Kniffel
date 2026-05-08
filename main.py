import pygame
import random
import sys

from player import Player
import rules
from dice import Dice
from score import FIELDS
from settings import WIN, FONT, BIG, DARK, WHITE, GREEN, GRAY, HOVER, ACCENT

pygame.init()

class Game:
    def __init__(self):
        self.clock=pygame.time.Clock()
        self.players=self.get_names()
        self.current=0
        self.dice=[Dice(150+i*80,300) for i in range(5)]
        self.over=False

    def get_names(self):
        names=[]
        text=""
        while True:
            WIN.fill(DARK)
            WIN.blit(BIG.render("Enter Names (ENTER = add)",True,WHITE),(250,200))
            WIN.blit(FONT.render(text,True,WHITE),(250,260))
            pygame.display.flip()

            for e in pygame.event.get():
                if e.type==pygame.QUIT: sys.exit()
                if e.type==pygame.KEYDOWN:
                    if e.key==pygame.K_RETURN:
                        if text:
                            names.append(Player(text))
                            text=""
                        if len(names)>=2: return names
                    elif e.key==pygame.K_BACKSPACE:
                        text=text[:-1]
                    else:
                        text+=e.unicode


    def next_turn(self):
        self.current=(self.current+1)%len(self.players)
        self.players[self.current].rolls=3
        for d in self.dice: d.kept=False

        if all(all(v is not None for v in p.card.data.values()) for p in self.players):
            self.over=True

    def draw_ui(self,player,scores):
        WIN.blit(FONT.render(f"{player.name} | Rolls: {player.rolls}",True,WHITE),(50,50))

        y=100
        for f in FIELDS:
            rect=pygame.Rect(700,y,300,30)
            val=player.card.data[f]

            color=ACCENT if player.card.free(f) else GRAY
            if rect.collidepoint(pygame.mouse.get_pos()) and player.card.free(f):
                color=HOVER

            pygame.draw.rect(WIN,color,rect,border_radius=6)

            txt=f"{f}: {val if val!=None else scores[f]}"
            WIN.blit(FONT.render(txt,True,DARK),(710,y+5))
            y+=35


    def winner(self):
        WIN.fill(DARK)
        results=[(p.name,p.card.total()) for p in self.players]
        win=max(results,key=lambda x:x[1])

        y=200
        for n,s in results:
            WIN.blit(BIG.render(f"{n}: {s}",True,WHITE),(300,y)); y+=60

        WIN.blit(BIG.render(f"Winner: {win[0]}",True,(0,255,0)),(300,100))
        pygame.display.flip()

        while True:
            for e in pygame.event.get():
                if e.type==pygame.QUIT: sys.exit()


    def run(self):
        while True:
            if self.over: self.winner()

            WIN.fill(GREEN)
            player=self.players[self.current]

            for d in self.dice: d.update()
            scores=rules.calc_scores(self.dice)

            for e in pygame.event.get():
                if e.type==pygame.QUIT: sys.exit()

                if e.type==pygame.KEYDOWN:
                    if e.key==pygame.K_SPACE and player.rolls>0:
                        for d in self.dice: d.roll()
                        player.rolls-=1

                if e.type==pygame.MOUSEBUTTONDOWN:
                    for d in self.dice:
                        if d.rect.collidepoint(e.pos): d.kept=not d.kept

                    y=100
                    for f in FIELDS:
                        rect=pygame.Rect(700,y,300,30)
                        if rect.collidepoint(e.pos) and player.card.free(f) and player.rolls<3:
                            player.card.data[f]=scores[f]
                            self.next_turn()
                        y+=35


            for d in self.dice: d.draw()
            self.draw_ui(player,scores)

            pygame.display.flip()
            self.clock.tick(60)

if __name__=="__main__":
    Game().run()