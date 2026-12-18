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
    },
        {
        "Song" : 'FreeBirdEurobeatRemix.mp3' ,
        "Title" : "Free Bird Eurobeat" ,
        "Image" : pygame.image.load("Free_Bird_Eurobeat_Screenshot.png") , 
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

button_location = []

def begin_button(bx,by,button_color1,button_color2,button_color3,button_name,width,height):
    button_color = (button_color1,button_color2,button_color3)
    text_color = (button_color1,0,button_color3)
    if len(button_name) > 10:
        fwidth = width + len(button_name)*15
    else:
       fwidth = width
    pygame.draw.rect(scron,button_color,[bx,by,fwidth,height])
    scron.blit( smallfont.render(button_name , True , text_color) , (bx,by))
    button_location.append(
        {
            "Name":button_name ,
            "locationx":bx , 
            "locationy":by ,
            "locationwidth" : fwidth,
            "locationheight" : height
        }
    )

def button_click(Name):
    for i in range(len(button_location)):
        if button_location[i]["Name"] == Name:
            cx = button_location[i]["locationx"]
            cy = button_location[i]["locationy"]
            cwidth = button_location[i]["locationwidth"]
            cheight = button_location[i]["locationheight"]
    if cx <= mouse[0] <= cx+cwidth and cy <= mouse[1] <= cy+cheight:
        return True


def playsong():
    pygame.mixer.music.load(playlist[current_song]["Song"])
    pygame.mixer.music.play(current_song)
    scron.fill((255, 255, 255))
    scron.blit(playlist[current_song]["Image"],(0,0))
    begin_button(x/2,y/2,255,100,255,'quit',140,40)
    for i in range(len(playlist)):
        begin_button(x - 250,y/2 + i * y/2/len(playlist),255,100,255,playlist[i]["Song"],140,40)
    begin_button(x/2 - 350,y/2,255,100,255,'pause',140,40)
    begin_button(x/2 -300,y/2 + 200,255,100,255,'previous',140,40)
    begin_button(x/2 - 100,y/2 + 200,255,100,255,'next',140,40)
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
                if button_click('quit') == True:
                    running = False
                for i in range(len(playlist)):
                    if button_click(playlist[i]["Song"]) == True:
                        current_song = i
                        playsong()
                if button_click('pause') == True:
                    if Paused == False:
                        pygame.mixer.music.pause()
                        Paused = True
                    elif Paused == True:
                        pygame.mixer.music.unpause()    
                        Paused = False
                if button_click('next') == True:
                    if current_song + 1 <= len(playlist) - 1:
                        current_song += 1
                        playsong()
                if button_click('previous') == True:
                    if current_song - 1 >= 0:
                        current_song -= 1
                        playsong()


    pygame.display.update()
