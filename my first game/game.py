import pygame
from sys import exit
from random import randint,choice

pygame.init()
screen =pygame.display.set_mode((600,400))
#pygame.display.set_caption("First game")
clock=pygame.time.Clock()
bg_music=pygame.mixer.Sound("sounds/music1.mp3")
bg_music.set_volume(0.3)


gameover=pygame.mixer.Sound("sounds/gameover.mp3")
game_over_playing=False

class Player(pygame.sprite.Sprite):
    def __init__(self):
          super().__init__()
          self.image=pygame.image.load('images/girl.png').convert_alpha()
          self.image=pygame.transform.scale(self.image,(100,120))
          self.rect=self.image.get_rect(center=(120,150))
          self.mask=pygame.mask.from_surface(self.image)
          new_rect=self.mask.get_bounding_rects()[0]
          self.rect=new_rect
          self.rect.center=(120,300)
          
         
          self.gravity=0
          self.jump=pygame.mixer.Sound("sounds/jump.ogg")
          self.jump.set_volume(0.5)

    def player_input(self):
            keys=pygame.key.get_pressed()
            if keys[pygame.K_SPACE] and self.rect.bottom>=200:
                self.gravity=-20
                self.jump.play()

    def apply_gravity(self):
        self.gravity+=1
        self.rect.y+=self.gravity                 
         


        if self.rect.bottom>=200:
            self.rect.bottom=200

    def update(self) :
         self.player_input()
         self.apply_gravity ()   

class Bird (pygame.sprite.Sprite)  :
    def __init__(self,type):
          super().__init__() 

          if type=="bird":
               bird_1=pygame.image.load('images/bird1.png')
               bird_1=pygame.transform.scale(bird_1,(70,80))
               bird_1=pygame.transform.flip(bird_1,True,False)

               bird_2=pygame.image.load('images/bird2.png')
               bird_2=pygame.transform.scale(bird_2, (70,80))

               self.frames=[bird_1,bird_2]
               self.frames_index=0

               self.image=self.frames[self.frames_index]

               self.rect=self.image.get_rect(midbottom=(600,150))
               self.speed=8

    def animation(self):
               self.frames_index+=0.1
               if self.frames_index>=len(self.frames):
                    self.frames_index=0
               self.image=self.frames[int(self.frames_index)]    

    def update(self):
               self.animation()
               self.rect.x-=self.speed
               if self.rect.right<0:
                    self.kill()


class Star(pygame.sprite.Sprite):
    def __init__(self,type):
        super().__init__()
        if type=="star":
             self.image=pygame.image.load('images/star1.gif').convert_alpha()
             self.image=pygame.transform.scale(self.image,(50,70))
             self.rect=self.image.get_rect(midbottom=(600,300))
             self.speed=8

    def update(self):
         self.rect.x-=self.speed
         if self.rect.right<0:
              self.kill()
         
                  
                
               
                          





               
               
         
                         


game_state="start"


score=0
start_time=0

player=pygame.sprite.GroupSingle()
player.add(Player())

thefont=pygame.font.Font('fonts/pixel.ttf',50)

thefont2=pygame.font.Font('fonts/pixel.ttf',25)

thegroundSurface=pygame.image.load('images/ground.png').convert()

game_name=thefont.render("JUMPING MASTER",False,"WHITE")
game_name_rect=game_name.get_rect(center=(300,100))

start_font=thefont2.render("Press the Space key to play !",False,"White")
start_font_rect=start_font.get_rect(center=(300,177))

girl=pygame.image.load('images/girl.png').convert_alpha()
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~










################################################
upgirl=pygame.transform.scale(girl,(100,120))



#!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!









gifstar=pygame.image.load('images/star1.gif').convert_alpha()

obstacles=pygame.sprite.Group()

################################%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%))))))))))))))
def display_score():
    c=(pygame.time.get_ticks()-start_time)//1000
    score=thefont.render(f'Score : {c}',False,(64,64,64))
    score_rect=score.get_rect(center=(300,50))
    screen.blit(score,score_rect)
    return c




   

def collisions(player,obstacles) :
     if obstacles:
          
            for obstacle in obstacles:
                if pygame.sprite.collide_mask(player.sprite,obstacle):
                    return True
            return False 
               
     
   



   



##################################################3

smallstar=pygame.transform.scale(gifstar,(100,100))
font_surface=thefont.render("",False,"#293F79")#$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
font_rect=font_surface.get_rect(center=(300,100))


retry_font=thefont2.render("Press the Space to play again !",False,"Black")
retry_rect=retry_font.get_rect(center=(300,150))

game_over=thefont.render('Game Over ',False,"black")


game_over_rect=game_over.get_rect(center=(300,100))





star_x_pos=-100


# starting the rectangle lesson : 

player_gravity =0
player_rect=upgirl.get_rect(center=(15,0))
# make it smaller : 

player_rect.inflate_ip(-60,-20)

#star_rect=smallstar.get_rect(midbottom=(100,300))


# make it smaller : 

#star_rect.inflate_ip(-30,-30)






#star_speed=8

obstacle_timer=pygame.USEREVENT+1
pygame.time.set_timer(obstacle_timer,1000)




while True:
        pygame.display.update()
        clock.tick(40) 
        
        for action in pygame.event.get():
            if action.type==pygame.QUIT:
                pygame.quit()
                exit()
            
                

            if action.type==pygame.MOUSEBUTTONUP:
                    if player_rect.collidepoint(action.pos):
                        player_gravity =-20
                        
            if action.type==pygame.KEYDOWN:
                    
                    if action.key==pygame.K_SPACE:

                        if game_state=="start":
                          game_state="play"
                          bg_music.stop()
                          
                    
                          start_time=pygame.time.get_ticks()
                         
                        
                   
                        elif  game_state=="play" :


                            
                            
                            
                            if player_rect.bottom>=300:

                              player_gravity=-20
                              

                        elif game_state=="lose":
                    
                 
                           game_state="play"
                           start_time=pygame.time.get_ticks()
                           gameover.stop()
                 
                
                           player_gravity=0
                           player_rect.bottom=300
                           obstacles.empty()
                           #star_rect.left = 600

            if game_state=="play" and (action.type==obstacle_timer):
                 
                 obstacles.add(choice([Bird('bird'),Star('star')]))
                               


        
                   
                  

            
                        
                          
                       
                                

        
                           
                                         

                   #((((((((((((((((((((((((((((((((((((((((((((()))))))))))))))))))))))))))))))))))))))))))))      





                   

                            
                            
                            
                            
                      
                            
     #((((((((((((((((((((((((((((((((((((((((((((()))))))))))))))))))))))))))))))))))))))))))))          
           
 


                             
           
     
          
                    

          # star_rect.x-=star_speed

        #if star_rect.right<0:
               #star_rect.left =600

        

      
  
            
    
      
 
        
       
        if game_state=="play":

                                  
            player_gravity +=1
            player_rect.y+=player_gravity
            if player_rect.bottom>=300:
               player_rect.bottom=300


        if collisions(player,obstacles):
             game_state="lose"       



    
                    
            


   

       


        #if game_state=="play" and player_rect.colliderect(obstacle_rect_list):
            #game_state="lose"
        


        if  game_state=="play":
            screen.blit(thegroundSurface,(0,0))
      
             
            
           
                
            screen.blit(font_surface,(font_rect))
            #screen.blit(smallstar,(star_rect))
            #screen.blit(upgirl,player_rect)
            player.draw(screen)
            player.update()
            obstacles.update()
            obstacles.draw(screen)
            score= display_score()
        elif game_state=="lose":
            game_over_playing=True
            gameover.play()
            screen.fill('RED')
            screen.blit(game_over, game_over_rect)
            screen.blit(upgirl,(250,200))
            screen.blit(retry_font,retry_rect)
            score_message=thefont2.render(f'Your Score is : {score}',False,"black")
            screen.blit(score_message,(177,320 ))
            

        else:
           screen.fill("Light Blue")
           screen.blit(game_name,game_name_rect)
           screen.blit(start_font,start_font_rect)
           screen.blit(upgirl,(250,200))
           bg_music.play()


          



        

        
      

            
          
    
    
          
      

    
    
    
    
          
          



    



       
     






    #@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
 
        




   
  

# THE IMPLEMEMTATION : 

    

        

    