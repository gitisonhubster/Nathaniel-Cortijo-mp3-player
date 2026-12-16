import pygame
pygame.mixer.init()
pygame.display.init()
pygame.font.init()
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
x = 80*10
y = 80 * 10 
scron = pygame.display.set_mode((x/800 * 800, x/800 * 800))
pygame.display.set_caption("Marcus Peterson Tres Player") 
pygame.mixer.music.set_volume(1.0)
Paused = False
scron.fill((255, 255, 255))
smallfont = pygame.font.SysFont('Corbel',35)
color = (255,0,255)
text = smallfont.render('quit' , True , color)


button_location = []

def begin_button(bx,by,button_color,button_name):
    pygame.draw.rect(scron,button_color,[bx,by,140,40])
    button_location.append(
        {
            "Name":button_name ,
            "locationx":bx , 
            "locationy":by ,
        }
    )

def button_click(Name):
    for i in button_location:
        if "Name" == Name:
            cx = "locationx"
            cy = "locationy"
    if x/2 <= mouse[0] <= x/2+140 and y/2 <= mouse[1] <= y/2+40:
        return True


def playsong():
    pygame.mixer.music.load(playlist[current_song]["Song"])
    pygame.mixer.music.play(current_song)
    scron.fill((255, 255, 255))
    scron.blit(playlist[current_song]["Image"],(0,0))
    begin_button(x/2,y/2,color,'quit')
    pygame.display.flip()

current_song = 0
playsong()

pygame.display.flip()

running = True

while running == True:
    mouse = pygame.mouse.get_pos()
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
                if current_song + 1 <= len(playlist) - 1:
                    current_song += 1
                    playsong()
            if event.key == pygame.K_LEFT:
                if current_song - 1 >= 0:
                    current_song -= 1
                    playsong()
        if event.type == pygame.MOUSEBUTTONDOWN:
                if x/2 <= mouse[0] <= x/2+140 and y/2 <= mouse[1] <= y/2+40:
                    running = False
                 
    # superimposing the text onto our button
    scron.blit(text , (x/2+50,y/2))
    
    # updates the frames of the game
    pygame.display.update()
