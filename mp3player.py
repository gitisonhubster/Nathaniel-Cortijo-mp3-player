import pygame
pygame.mixer.init()
pygame.display.init()
im = []
scron = pygame.display.set_mode((400, 800), pygame.RESIZABLE, pygame.FULLSCREEN )
pygame.display.set_caption("Marcus Peterson Tres Player")
pygame.mixer.music.load('Union_Dixie_Trap_Remix.mp3')
im.append(pygame.image.load("Screenshot20261123095326.png"))
pygame.mixer.music.set_volume(1.0)
pygame.mixer.music.play(1)
Paused = False

scron.blit(im[0],(0,0))

pygame.display.flip()

running = True

while running == True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if Paused == False:
                    pygame.mixer.music.pause()
                    Paused = True
                elif Paused == True:
                    pygame.mixer.music.unpause()    
                    Paused = False
        if event.type == pygame.VIDEORESIZE:
            pygame.display.flip


