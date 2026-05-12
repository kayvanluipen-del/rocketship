import pygame
from pygame.locals import*
from time import*
pygame.init()

screen = pygame.display.set_mode((600,600))
play_x = 200
play_y = 200

keys = [False,False,False,False]

caractor = pygame.image.load("images/rocket.png")
background = pygame.image.load("images/bg.png")
 
while play_y < 600:
    screen.blit(background,(0,0))
    screen.blit(caractor,(play_x,play_y))
    pygame.display.flip()
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            exit(0)
        if event.type==pygame.KEYDOWN:
            if event.key==K_UP:
                keys[0]=True
            elif event.key==K_LEFT:
                keys[1]=True
            elif event.key==K_RIGHT:
                keys[2]=True
            elif event.key==K_DOWN:
                keys[3]=True
        if event.type==pygame.KEYUP:
            if event.key==K_UP:
                keys[0]=False
            elif event.key==K_LEFT:
                keys[1]=False
            elif event.key==K_RIGHT:
                keys[2]=False
            elif event.key==K_DOWN:
                keys[3]=False
    if keys[0]:
        if play_y >0:
            play_y-=7
    elif keys[1]:
        if play_x >0:
            play_x-=2
    elif keys[2]:
        if play_x <600:
            play_x+=2
    elif keys[3]:
        if play_y <600:
            play_y+=7
    play_y+=5
    sleep(0.05)

print("Game Over")
    












