import pygame
pygame.mixer.init()
pygame.display.init()
playlist = [
    {
        "Song" : 'Union_Dixie_Trap_Remix.mp3' ,
        "Title" : "Union Dixie Trap Remix" ,
        "Image" : pygame.image.load("Screenshot20261123095326.png") , 
    },
    {
        "Song" : 'PokémonWindsandPokémonWaves_MainThemeRecording__BehindtheScenes_.mp3' ,
        "Title" : "Pokemon Winds And Waves" ,
        "Image" : pygame.image.load("Screenshot20261123095420.png") , 
    }
]
scron = pygame.display.set_mode((800, 800))
pygame.display.set_caption("Marcus Peterson Tres Player")
pygame.mixer.music.set_volume(1.0)
Paused = False
scron.fill((255, 255, 255))

def playsong():
    pygame.mixer.music.load(playlist[current_song]["Song"])
    pygame.mixer.music.play(current_song)
    scron.blit(playlist[current_song]["Image"],(0,0))
    pygame.display.flip()

current_song = 0
playsong()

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
            if event.key == pygame.K_RIGHT:
                current_song += 1
                playsong()
            if event.key == pygame.K_LEFT:
                current_song -= 1
                playsong()

