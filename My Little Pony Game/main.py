from  sys import exit 
import pygame 
from random import choice ,randint,random
import os 



# set the game  : 

pygame.init()
pygame.mixer.init()
screen=pygame.display.set_mode((800,600))
clock=pygame.time.Clock()


# variables : 
background=pygame.image.load("images/farm.jpg")
start_screen=pygame.image.load("images/1.jpg")
apple_sound=pygame.mixer.Sound("sounds/whistle.mp3")
lose_background=pygame.image.load("images/2.jpg")
lose_sound=pygame.mixer.Sound("sounds/lose.mp3")
win_background=pygame.image.load("images/3.jpg")
win_sound=pygame.mixer.Sound("sounds/wincute.mp3")
heart=pygame.image.load("images/heart.png")
heart_small=pygame.transform.scale(heart,(100,100))

hearts=3
collected_apples=0
game_duration=35000

game_state="start"
font=pygame.font.Font(None,45)







# classes : 

class Apple (pygame.sprite.Sprite):
    def __init__(self):
       super().__init__()
       self.image=pygame.image.load("images/apple1.png").convert_alpha()
       self.image=pygame.transform .scale(self.image,(60,60))
       

       self.rect=self.image.get_rect()
       


       self.rect.x=randint(0,800-self.rect.width)
       
       self.speed=randint(3,7)
       

    def update(self):
          self.rect.y+=self.speed 
          
          if self.rect.top>screen.get_height() :
            
          

            self.rect.y=-self.rect.height

            self.rect.x=randint(0,400-self.rect.width)
            
            
            
            self.speed=randint(2,3)
            
            

            
                  
            return True
          return False
       

apples_group=pygame.sprite.Group()
for i in range(1):
      apples_group.add(Apple())

         



def load_frames(path):
        frames=[]
        for file in sorted(os.listdir(path)):
            if file.endswith(".gif"):
                img=pygame.image.load(os.path.join(path,file)).convert_alpha()
                img=pygame.transform.scale(img,(400,300))
                w,h=img.get_size()
                img=img.subsurface((0,0,w-40,h))
                frames.append(img)

        return frames   



class Player :
    def __init__(self):
        self.pos=[250,250]
        self.walk_frames=load_frames("assets/horse")  
        
        self.frame_index=0 
        self.animation_speed=0.50
        
        self.basket=pygame.image.load("assets/horse/basket.png").convert_alpha()
        self.basket=pygame.transform.scale(self.basket,(100,100))
        
        self.base_speed=8
        self.current_speed=5
        self.acc=3
        self.max_speed=13


        self.direction="left"
        
        
        
        
        

        # the basket pos:
        self.point=(155,75)

    def update(self,moving):
      if moving:
        
        self.frame_index += self.animation_speed
        if self.frame_index>=len(self.walk_frames):
            
                self.frame_index=0

      else:
              self.frame_index=0    

              
   


        
    def draw(self,screen):
        frame=self.walk_frames[int(self.frame_index)]
        self.point=(155,75)
        
        
        if self.direction=="right":
             frame=pygame.transform.flip(frame,True,False)    
             self.point=(90,75)

        screen.blit(frame,self.pos)    
        basket_pos=[self.pos[0]+self.point[0],self.pos[1]+self.point[1]]   
        screen.blit(self.basket,basket_pos) 


        self.basket_rect=pygame.Rect(basket_pos[0],basket_pos[1],self.basket.get_width(),self.basket.get_height())     
        




    def collisions (self,apples_group):
                for apple in apples_group:
                    
                    if self.basket_rect.colliderect(apple.rect):
                        apple.kill()

                        return True
                return False 
    
    


myplayer=Player()


# TIMERS : 

apples_timer=pygame.time.get_ticks()







# while loop :
while True:
    
    clock.tick(30)


    for event in pygame.event.get() :

        if event.type==pygame.QUIT:
            exit()
        
    keys =pygame.key.get_pressed()
    
            
    if game_state=="start":
        start_time=pygame.time.get_ticks()  
          
            
        
        if keys[pygame.K_SPACE]:
             
                        
             game_state="play"
             
            
                 
                  
            
    
            
                 
    current_time=pygame.time.get_ticks()
    if game_state=="play":
     
     apple_text = font.render( str(collected_apples), True, "black")
     screen.blit(apple_text,(200,120))
     
     
   
    if keys[pygame.K_LEFT]:
                    myplayer.pos[0]-=myplayer.current_speed
                    myplayer.direction="left"

                        

    if keys[pygame.K_RIGHT]:
                        myplayer.pos[0]+=myplayer.current_speed
                        myplayer.direction="right"
    

    if keys[pygame.K_RIGHT] or keys[pygame.K_LEFT]:
        myplayer.current_speed+=myplayer.acc
        myplayer.animation_speed=myplayer.current_speed/ 55
        if myplayer.current_speed>myplayer.max_speed:
                  myplayer.current_speed=myplayer.max_speed
    else:
              myplayer.current_speed=myplayer.base_speed 

    moving=keys[pygame.K_RIGHT] or keys [pygame.K_LEFT]
    myplayer.update(moving)
         
                

    left_time=game_duration-(current_time-start_time)
    left_time_sec=left_time//1000

    timer_display=font.render(str(left_time_sec),True,"white")          
    
    if hearts<=0 and game_state!="lose" and game_state=="play":
          game_state="lose"
          lose_sound.play()
    if left_time_sec<=0 and  game_state!="lose" and game_state=="play":
          game_state="lose" 
          lose_sound.play()                      
                 
    if collected_apples>=15 and game_state!="win" and game_state=="play":
          game_state="win"
          win_sound.play()



    if current_time-apples_timer>1000:
          apples_group.add(Apple())  
          apples_timer=current_time  

    if game_state=="play":
          
      for apple in apples_group:
            if apple.update():
                  hearts-=1 
                  apple_sound.play()                     


    if game_state=="lose":
          if keys[pygame.K_SPACE]:
            game_state="play"
                
            hearts=3
            collected_apples=0
            game_duration=35000
            start_time = pygame.time.get_ticks()
    if game_state=="win":
          if keys[pygame.K_SPACE]:
            game_state="play"
            hearts=3
            collected_apples=0
            game_duration=35000
            start_time = pygame.time.get_ticks()
                        
   




    



# drawing : 

          
    
    screen.blit(background,(0,0))
    apples_group.update()  
    apples_group.draw(screen)  
    myplayer.draw(screen)
        
    if  myplayer.collisions (apples_group) :
          
          collected_apples+=1

    if game_state=="start":
          screen.blit(start_screen,(0,0))
    elif game_state=="play":
                      
        pygame.draw.circle(screen,(240,128,128),(120,120),40)
        screen.blit(timer_display,(100,100))
        
        
        screen.blit(apple_text,(200,50))
        
        
        
        for i in range(hearts):
           screen.blit(heart_small,(210+i*133,40))
        
        
    elif game_state=="lose":
          screen.blit(lose_background,(0,0))  
          apple_sound.stop()  
          
          

    elif game_state=="win":
          screen.blit(win_background,(0,0))    
          apple_sound.stop()
          lose_sound.stop() 
         

    pygame.display.update()            
    
    
   
    



   

