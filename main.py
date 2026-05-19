# initial
import asyncio
import random
import math
import pygame
pygame.init()
screen = pygame.display.set_mode((800,400))

async def main():
    k=0

    bx= 0 
    by=0

    blRect = 0

    a = 0



    screen = pygame.display.set_mode((800,400))
    pygame.display.set_caption("Spider_Man!")
    clock = pygame.time.Clock()

    test_font = pygame.font.Font('assets/HOMOARAK.ttf', 50)
    active_game = False
    score_stuff = 0
    #########################################################################################
    #music


    music_file = 'assets/backgMusic.ogg'
    pygame.mixer.music.load(music_file)
    # Play the music in an infinite loop for continuous background sound
    pygame.mixer.music.play(-1)

    pygame.mixer.music.set_volume(1.15)


    jump = pygame.mixer.Sound("assets/jump.ogg")
    jump.set_volume(0.55)
    fire = pygame.mixer.Sound("assets/bl.ogg")
    fire.set_volume(0.55)

    lose= pygame.mixer.Sound("assets/lose2.ogg")
    lose.set_volume(0.55)


    ##########################################################################################
    ###########################################################################################
    #clouds


    cloud_surface = pygame.image.load("assets/cloud.png").convert_alpha()
    cloud_surface = pygame.transform.scale(cloud_surface,(100,50))
    cloud_rect1 = cloud_surface.get_rect(center =(100,50))
    cloud_rect2 = cloud_surface.get_rect(center =(280,150))
    cloud_rect3 = cloud_surface.get_rect(center =(300,200))
    cloud_rect4 = cloud_surface.get_rect(center =(200,100))
    cloud_rect5 = cloud_surface.get_rect(center =(350,210))
    cloud_rect6 = cloud_surface.get_rect(center =(500,180))

    cl_list =[cloud_rect1,cloud_rect2,cloud_rect3,cloud_rect4,cloud_rect5,cloud_rect6]





    ###########################################################################################
    ###########################################################################################
    # --- Setup (Before the loop) ---
    # Create a surface for the fade effect
    fade_surface = pygame.Surface((200, 200))
    fade_surface.set_alpha(20) # 0 is invisible, 255 is solid. Try 15-30 for trails.
    fade_surface.fill((0, 0, 0)) # Match your background color

 
    #########################################################################################
    #scenes(surfaces and stuff)

        #scene active game true
    back_surface = pygame.image.load("assets/backg.png").convert_alpha()
    back_surface = pygame.transform.scale(back_surface,(800,400))

    ground_surface = pygame.image.load("assets/ground.png").convert_alpha()
    ground_surface = pygame.transform.scale(ground_surface,(800,100))


    # obstacle stuff
    snail_surface = pygame.image.load("assets/snail.png").convert_alpha()
    snail_surface = pygame.transform.scale(snail_surface,(50,50))


    mos_surface = pygame.image.load("assets/mosquito.png").convert_alpha()
    mos_surface = pygame.transform.scale(mos_surface,(50,50))


    #obstackele funtions of

    obs_list = []   


    def obs_move(obs_list,k):
        if obs_list:
            for obs_rect in obs_list:
                

                if obs_rect.bottom <= 320:
                    screen.blit(mos_surface,obs_rect)
                    obs_rect.x -=3

                    ###########################3
                    obs_rect.y +=1.5*(math.sin(k))
                    k +=0.1
                    if obs_rect.left <=-40:obs_rect.left = 840 
                    # print(f"mos ran ${k}")

                    ###############################3
                    
                else: 
                    screen.blit(snail_surface,obs_rect)
                    obs_rect.x -=3

                
            obs_list = [obs_rect for obs_rect in obs_list if obs_rect.x > -100]   
            return obs_list, k
        else: return [], k


    def col(obs,hero,blrect): #collisons

        if obs:
         for index, obs_rect in enumerate(obs):
            if hero.colliderect(obs_rect):
                lose.play()
                return False
        
            if blrect:
                if blrect.colliderect(obs_rect):
                    print(f"Collision at index: {index}")
                    # Now you can use 'index' to do things like:
                    obs.pop(index)

                    

        return True

    def buletMotion(bx):

        print("andar ata hai")
        bx +=5

        return bx

    bltMotion = False
    gravityB= 0

    #######################################################################################
        # hero stuff

    hero_surface = pygame.image.load("assets/super.png").convert_alpha()
    hero_surface = pygame.transform.scale(hero_surface,(30,30))
    hero_rect = hero_surface.get_rect(midbottom =(50,300))

        #left right motion of hero
    gor =0
    gol =0
    def right():
        hero_rect.x +=5
    def left():     
        hero_rect.x -=5

        #gravity
    gravity = 0    

    # --------------------------------------------------------------------
        #scene active game False
    hero_stand = pygame.image.load("assets/super.png").convert_alpha()
    hero_stand= pygame.transform.rotozoom(hero_stand,0,1.2)
    hero_srect = hero_stand.get_rect(center =(400,150))

    title = test_font.render("Spider_MaN!",True,"red")
    t_rect = title.get_rect(center = (400,50))

    restart_surface = test_font.render("New Game", True, "Violet")
    res_rect = restart_surface.get_rect(center=(400,300))   


    # score at end
    def sct(score_stuff):
        sc = test_font.render(f"Score:{score_stuff}",True,"red")
        sc_rect = sc.get_rect(center = (400,300))
        screen.blit(sc,sc_rect)
    #note: at this  scene either "new game" or "last score " will be displayed


    #score at ative game true
    score_time =0
    def score():
        
        scor= pygame.time.get_ticks()/1000 - score_time
        scor_surf = test_font.render(f"score: {int(scor)}",False,(34,34,54))
        scor_rect= scor_surf.get_rect(center = (400,50))
        screen.blit(scor_surf,scor_rect)
        return int(scor)



    #########################################################################################
    # HERER

    #########################################################################################

    #timers

    obstacke_event = pygame.USEREVENT +1
    pygame.time.set_timer(obstacke_event,1500)

    # game loop




    while True:

    # event capture
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == obstacke_event and active_game == True:
             if random.randint(0,2): 
                obs_list.append(snail_surface.get_rect(midbottom =(random.randint(900,1100),335)))  

             else:
                obs_list.append(mos_surface.get_rect(midbottom =(random.randint(900,901),270)))  

                        


    # keydown stuff
            if event.type == pygame.KEYDOWN:
                
                if event.key == pygame.K_SPACE  or event.key == pygame.K_UP:
                    if hero_rect.y >=300:
                        gravity = -15    
                        jump.play()

                if event.key == pygame.K_f:

                    bx = hero_rect.x
                    by = hero_rect.y
                    bltMotion = True
                    fire.play()

                    

                if event.key == pygame.K_RIGHT:
                    gor =1
                    
                if event.key == pygame.K_LEFT:
                    gol =1

    #key up stuff                
            if event.type == pygame.KEYUP:
                
                if event.key == pygame.K_RIGHT:
                    gor =0
                if event.key == pygame.K_LEFT:
                    gol =0
                
    #mouse event            
            if event.type == pygame.MOUSEBUTTONDOWN:

                if hero_rect.collidepoint(event.pos):
                    gravity = -20

                if res_rect.collidepoint(event.pos):
                    active_game = True  


            
                            
    # game activity
    #
    # active game true                        
        if active_game:
                # pygame.mixer.music.set_volume(0.15)

                
            
            
        #Blits(and stuff)

        

            #background
                screen.blit(back_surface,(a,0))
                
                screen.blit(ground_surface, (0,310))

            #obstackle

                obs_list, k = obs_move(obs_list,k)

            #collision
                # active_game = col(obs_list, hero_rect,blRect)

            

    #clouds$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$44
            # @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@222


                screen.blit(cloud_surface,cloud_rect1)
                cloud_rect1.x +=1
                screen.blit(cloud_surface,cloud_rect2)
                cloud_rect2.x +=2.5
                screen.blit(cloud_surface,cloud_rect3)
                cloud_rect3.x +=1.5
                screen.blit(cloud_surface,cloud_rect4)
                cloud_rect4.x +=2.4
                screen.blit(cloud_surface,cloud_rect5)
                cloud_rect5.x +=1.2
                screen.blit(cloud_surface,cloud_rect6)
                cloud_rect6.x +=2.3

                for i in cl_list:

                    if i.x >=800:
                        i.x= -40


            #bullete
            
        

                print(bltMotion)
                if bltMotion == True:
                    a= a+1
                    blRect = pygame.draw.circle(screen, (255,3,3), (bx, by), 5)
                    bx = buletMotion(bx)
                    print(bx)

                #verticle motion for blt
                gravityB +=0.1
                by += gravityB
                if by>=330: 
                    by =330
                    a= 0
                    bltMotion = False
                    blRect = pygame.draw.circle(screen, (255,3,3), (0, 0), 5)
                    gravityB = 0
                    #ground level

                # screen.blit(fade_surface, (100, 0))

            
            #hero
                screen.blit(hero_surface, hero_rect)

                #verticle motion
                gravity +=1
                hero_rect.y += gravity
                if hero_rect.y>=300: hero_rect.y =300#ground level

                #horizontal motion 
                if gor ==1: right()
                if gol ==1: left()

            

        

                #score
                score_stuff=score()    
            


    #active game false
        else:
            # screen fill red, title, hero image
            screen.fill((88, 231, 247))
            screen.blit(title,t_rect)
            screen.blit(hero_stand,hero_srect)
            obs_list.clear()

            #newgame or score
            if score_stuff == 0:
                screen.blit(restart_surface,res_rect)
            else:
             sct(score_stuff)      
             score_time = pygame.time.get_ticks()/1000

            #sound
            pygame.mixer.music.set_volume(0.5)

    # game update last lines clock and disp update
        pygame.display.update()
        clock.tick(50)
        await asyncio.sleep(0)


asyncio.run(main())