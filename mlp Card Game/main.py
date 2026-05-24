import pygame
import random 


pygame.init()


#initalize the window : 




screen=pygame.display.set_mode((800,600))

#sounds:

heart_lose=pygame.mixer.Sound("sounds/heart_lose.mp3")
win=pygame.mixer.Sound("sounds/cute.wav")
flip=pygame.mixer.Sound("sounds/flip.mp3")
click=pygame.mixer.Sound("sounds/click.wav")



# buttons : 

play=pygame.image.load("images/4.png")
play_rect=play.get_rect(center=(600,450))
play.set_colorkey((255,255,255))

play_again=pygame.image.load("images/5.png")
play_again_rect=play_again.get_rect(center=(400,500))
play_again.set_colorkey((255,255,255))



#Pics : 

main_b=pygame.image.load("images/b.jpg")
main_b=pygame.transform.scale(main_b,(800,600))

############################################
start_screen=pygame.image.load("images/1.png")

win_screen=pygame.image.load("images/3.png")

lose_screen=pygame.image.load("images/2.png")


heart_pic=pygame.image.load("images/p.png")
heart_pic=pygame.transform.scale(heart_pic,(50,50))

twailight_front=pygame.image.load("images/tf.jpg")
twailight_front=pygame.transform.scale(twailight_front,(115,185))

back=pygame.image.load("images/d.jpg")
back=pygame.transform.scale(back,(115,185))


rainbow=pygame.image.load("images/df.jpg")
rainbow=pygame.transform.scale(rainbow,(115,185))


flutter=pygame.image.load("images/ff.png")
flutter=pygame.transform.scale(flutter,(115,185))


rarity=pygame.image.load("images/rf.jpg")
rarity=pygame.transform.scale(rarity,(115,185))


pinky=pygame.image.load("images/pf.jpg")
pinky=pygame.transform.scale(pinky,(115,185))

apple=pygame.image.load("images/af.jpg")
apple=pygame.transform.scale(apple,(115,185))




#Store the Cards:

cards = [
  
    {'front': twailight_front, 'back': back, 'pos': (20, 100), 'flipped': False},
    {'front': twailight_front, 'back': back, 'pos': (150,320), 'flipped': False},
    {'front': rainbow, 'back': back, 'pos': (670, 320), 'flipped': False},
    {'front': rainbow, 'back': back, 'pos': (410,100), 'flipped': False},
    {'front': flutter, 'back': back, 'pos': (410, 320), 'flipped': False},
    {'front': flutter, 'back': back, 'pos': (20,320), 'flipped': False},
    
 
    {'front': rarity, 'back': back, 'pos': (670, 100), 'flipped': False},
    {'front': rarity, 'back': back, 'pos': (540, 320), 'flipped': False},
    {'front': pinky, 'back': back, 'pos': (280,320), 'flipped': False},
    {'front': pinky, 'back': back, 'pos': (540, 100), 'flipped': False},
    {'front': apple, 'back': back, 'pos': (150,100), 'flipped': False},
    {'front': apple, 'back': back, 'pos':(280, 100), 'flipped': False}
]


# Waiting Logic : 



# Show The Cards before Start playing:

for card in cards:
    card['flipped']=True
start_time=pygame.time.get_ticks()    
duration=10000
showing_at_start=True

####################################################

random.shuffle(cards)

matched_cards=[]

hearts=3

wait_timer=0
selection=[]



game_state='start'

while True:
    mx,my=pygame.mouse.get_pos()
    current_time=pygame.time.get_ticks()

    #start screen :

    if game_state=='start':

        screen.blit(start_screen,(0,0))
        screen.blit(play,play_rect)
    #play screen :    
    elif game_state=='play':
        screen.blit(main_b,(0,0))  
        for h in range(hearts):
                screen.blit(heart_pic,(10 + (h * 50), 10))  

    # display cards for 10 seconds :
        if showing_at_start :
           if current_time-start_time>duration:
           
            for card in cards:
                card['flipped']=False
                showing_at_start=False
#draw the cards :
        for card in cards :   
                    if card['flipped']:
                            screen.blit(card['front'],card['pos'])
                    else: 
                            screen.blit(card['back'],card['pos'])          
            
#waiting timer logic
        if wait_timer!=0:
           if current_time-wait_timer>1000:
            if len(selection) >= 2:
                selection[0]['flipped']=False
                selection[1]['flipped']=False
                selection=[]
                wait_timer=0

        #check winning /losing:

        count_flipped=0
        for card in cards :
            if card['flipped']:
                        count_flipped+=1
            if count_flipped==12 and wait_timer==0 and not showing_at_start:
                    game_state='win'
                    win.play()    
                        
 
        
  

        if hearts <= 0:
            game_state = 'lose'

        #winning screen :

    elif game_state=='win':
        screen.blit(win_screen,(0,0))    
        screen.blit(play_again,play_again_rect)  

    elif game_state == 'lose':
        screen.blit(lose_screen, (0, 0))
        screen.blit(play_again, play_again_rect)    
        
        
     





   

  
        
       # actions :



    for action in pygame.event.get():
      

       if action.type==pygame.QUIT:
           exit()
       if action.type==pygame.MOUSEBUTTONDOWN:
             
            if game_state == 'start':
              if play_rect.collidepoint(mx, my):
                  click.play()
                  hearts = 3
                  selection = []
                  random.shuffle(cards)
                  for card in cards: card['flipped'] = True
                  showing_at_start = True
                  start_time = pygame.time.get_ticks()
                  game_state = 'play'

            elif game_state == 'win' or game_state == 'lose':
              if play_again_rect.collidepoint(mx, my):
                  click.play()
                
                  hearts = 3
                  selection = []
                  random.shuffle(cards)
                  for card in cards: 
                      card['flipped'] = True 
                  showing_at_start = True
                  start_time = pygame.time.get_ticks()
                  game_state = 'play' 
            
            
           
            if not showing_at_start and wait_timer==0 and len(selection)<2:
              mx,my=pygame.mouse.get_pos()
             
         
              for card in cards:
                  x,y=card['pos']
                  w,h=card['front'].get_size()  
                  if x<=mx<=x+w and y<=my<=y+h and not card['flipped']:
                    card['flipped']=True
                    selection.append(card)
                    flip.play()


                  if len(selection)==2:
                    if selection[0]['front']==selection[1]['front']:
                        print("Matched")
                        selection=[] 
                    else:
                        print("Unmatched")   
                        hearts-=1 
                        heart_lose.play()
                        wait_timer = pygame.time.get_ticks()

                    break   
                
        


    pygame.display.update()
  

