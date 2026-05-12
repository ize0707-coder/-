import pygame
import sys
import random
import math
import time
import pyautogui

screen_size = pyautogui.size()
pygame.mixer.pre_init(44100, -16, 2, 128)
pygame.init()
clock = pygame.time.Clock()
screen = pygame.display.set_mode(screen_size)
WIDTH, HEIGHT = screen.get_width(), screen.get_height()
bgcolor=(100, 100, 110)
bg_onoff=1
sound_onoff=1
bgmusic = pygame.mixer.Sound("slowbgmusic2.wav")
bgmusic.set_volume(0.25)
bgmusic.play(-1)
if bg_onoff==0:
    bgmusic.stop()
frame_count_delay=0
while 1:
    font = pygame.font.Font("Sam3KRFont.ttf", 60)
    text_surface = font.render(("SPACE 키를 눌러 시작하세요"), True, (250, 250, 250))
    text_rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT-100))
    screen.blit(text_surface, text_rect)
    pygame.display.flip()
    for event in pygame.event.get():
        if event.type == pygame.KEYUP or event.type == pygame.MOUSEBUTTONDOWN:
            once_run=1
            heat=0
            heal=0
            frame_count_green_heart=-51
            frame_count_green_heart2=-51
            frame_count_heart=-51
            frame_count_heart2=-51
            damage=0
            defense=0
            _RADIUS = 5*WIDTH//1920
            PLAYER_RADIUS = 25*WIDTH//1920
            Monster_RADIUS = 7.5*WIDTH//1920
            Arrow_RADIUS = 3*WIDTH//1920
            Magic_RADIUS = 15*WIDTH//1920
            Sword_RADIUS = 3*WIDTH//1920
            icicle_RADIUS = 1*WIDTH//1920
            Monster_SPEED = 1*2
            SPAWN_INTERVAL = 720
            Arrow_SPEED = 40
            Magic_SPEED = 4*2
            Sword_SPEED = 10
            icicle_SPEED = 30*2
            player_pos = [WIDTH // 2, HEIGHT // 2]
            player_speed = 2*Monster_SPEED
            attack_p=0
            Monsters = []
            Arrows=[]
            Swords=[]
            Magics=[]
            icicles=[]
            jobs = ["궁수","검사","마법사","치유사"]
            second_jobs=[["","저격수","레인저","큐피트"],["암살자","","마검사","전사"],["원소술사","닌자","","흡혈귀"],["정령술사","사신","네크로멘서",""]]
            job2_color=[[(200, 200, 200),(100, 100, 160),(100, 225, 100),(220, 130, 190)],[(80, 50, 120),(200, 0, 0),(200, 50, 20),(70, 70, 90)],[(155, 0, 100),(155, 0, 50),(0, 0, 255),(255, 0, 55)],[(200, 200, 255),(255, 50, 80),(20, 100, 20),(0, 155, 0)]]
            frame_count = 0
            count_V=0
            Pcolors=[bgcolor,bgcolor,bgcolor,bgcolor]
            class Player(pygame.sprite.Sprite):
                def __init__(self,job,choosing):
                    global player_pos
                    super().__init__()
                    if job==0:
                        if choosing:
                            self.original_image = pygame.image.load("아처/archer_48.png")
                            self.image = pygame.transform.scale(self.original_image, (450, 450))
                        else:
                            self.original_image = pygame.image.load("아처/archer_1.png")
                            self.image = pygame.transform.scale(self.original_image, (60, 60))
                    if job==1:
                        if choosing:
                            self.original_image = pygame.image.load("검사/sword_20.png")
                            self.image = pygame.transform.scale(self.original_image, (450, 450))
                        else:
                            self.original_image = pygame.image.load("검사/sword_1.png")
                            self.image = pygame.transform.scale(self.original_image, (60, 60))
                    if job==3:
                        if choosing:
                            self.original_image = pygame.image.load("치유사/healer_20.png")
                            self.image = pygame.transform.scale(self.original_image, (450, 450))
                        else:
                            self.original_image = pygame.image.load("치유사/healer_1.png")
                            self.image = pygame.transform.scale(self.original_image, (60, 60))
                    if job==2:
                        if choosing:
                            self.original_image = pygame.image.load("마법사/wizard_8.png")
                            self.image = pygame.transform.scale(self.original_image, (300, 400))
                            self.rect = self.image.get_rect()
                            self.rect.x = player_pos[0]-160
                            self.rect.y = player_pos[1]-160
                        else:
                            self.original_image = pygame.image.load("마법사/wizard_1.png")
                            self.image = pygame.transform.scale(self.original_image, (40, 60))
                            self.rect = self.image.get_rect()
                            self.rect.x = player_pos[0]-17*4/3
                            self.rect.y = player_pos[1]-27.5*4/3
                    if choosing:
                        if job!=2:
                            self.rect = self.image.get_rect()
                            self.rect.x = player_pos[0]-220
                            self.rect.y = player_pos[1]-200
                    else:
                        if job!=2:
                            self.rect = self.image.get_rect()
                            self.rect.x = player_pos[0]-22.5*4/3
                            self.rect.y = player_pos[1]-27.5*4/3
                def attack(self,attack_count):
                    global player_pos,attack_p
                    if job==0:
                        if pygame.mouse.get_pos()[0] > player_pos[0]:
                            attack_p=39
                        if pygame.mouse.get_pos()[0] < player_pos[0]:
                            attack_p=13
                        self.original_image = pygame.image.load(f"아처/archer_{attack_count+attack_p}.png")
                    if job==1:
                        if pygame.mouse.get_pos()[0] > player_pos[0]:
                            attack_p=18
                        if pygame.mouse.get_pos()[0] < player_pos[0]:
                            attack_p=6
                        self.original_image = pygame.image.load(f"검사/sword_{attack_count+attack_p}.png")
                    if job==3:
                        if pygame.mouse.get_pos()[0] > player_pos[0]:
                            attack_p=21
                        if pygame.mouse.get_pos()[0] < player_pos[0]:
                            attack_p=7
                        if attack_count+attack_p < 29:
                            self.original_image = pygame.image.load(f"치유사/healer_{attack_count+attack_p}.png")
                    self.image = pygame.transform.scale(self.original_image, (60, 60))
                    self.rect = self.image.get_rect()
                    self.rect.x = player_pos[0]-22.5*4/3
                    self.rect.y = player_pos[1]-27.5*4/3
                    if job==2:
                        if pygame.mouse.get_pos()[0] > player_pos[0]:
                            attack_p=10
                        if pygame.mouse.get_pos()[0] < player_pos[0]:
                            attack_p=5
                        if attack_count+attack_p-1<12:
                            self.original_image = pygame.image.load(f"마법사/wizard_{attack_count+attack_p-1}.png")
                        self.image = pygame.transform.scale(self.original_image, (40, 60))
                        self.rect = self.image.get_rect()
                        self.rect.x = player_pos[0]-17*4/3
                        self.rect.y = player_pos[1]-27.5*4/3
                def move(self,player_pos,attack_count):
                    global keys,attack_p
                    if job==0 and Arrow_ON==0:
                        if keys[pygame.K_d]:
                            attack_p=39
                            self.original_image = pygame.image.load(f"아처/archer_{attack_count+attack_p}.png")
                        if keys[pygame.K_a]:
                            attack_p=13
                            self.original_image = pygame.image.load(f"아처/archer_{attack_count+attack_p}.png")
                        if keys[pygame.K_w]:
                            attack_p=0
                            self.original_image = pygame.image.load(f"아처/archer_{attack_count+attack_p}.png")
                        if keys[pygame.K_s]:
                            attack_p=26
                            self.original_image = pygame.image.load(f"아처/archer_{attack_count+attack_p}.png")
                    if job==1 and Sword_ON==0:
                        if keys[pygame.K_d]:
                            K_D=0
                            attack_p=18
                            self.original_image = pygame.image.load(f"검사/sword_{attack_count+attack_p}.png")
                        if keys[pygame.K_a]:
                            attack_p=6
                            self.original_image = pygame.image.load(f"검사/sword_{attack_count+attack_p}.png")
                        if keys[pygame.K_w]:
                            attack_p=0
                            self.original_image = pygame.image.load(f"검사/sword_{attack_count+attack_p}.png")
                        if keys[pygame.K_s]:
                            attack_p=12
                            self.original_image = pygame.image.load(f"검사/sword_{attack_count+attack_p}.png")
                    if job==3 and icicle_ON==0:
                        if keys[pygame.K_d]:
                            attack_p=21
                            self.original_image = pygame.image.load(f"치유사/healer_{attack_count+attack_p}.png")
                        if keys[pygame.K_a]:
                            attack_p=7
                            self.original_image = pygame.image.load(f"치유사/healer_{attack_count+attack_p}.png")
                        if keys[pygame.K_w]:
                            attack_p=0
                            self.original_image = pygame.image.load(f"치유사/healer_{attack_count+attack_p}.png")
                        if keys[pygame.K_s]:
                            attack_p=14
                            self.original_image = pygame.image.load(f"치유사/healer_{attack_count+attack_p}.png")
                    self.image = pygame.transform.scale(self.original_image, (60, 60))
                    self.rect = self.image.get_rect()
                    self.rect.x = player_pos[0]-22.5*4/3
                    self.rect.y = player_pos[1]-27.5*4/3
                    if job==2 and Magic_ON==0:
                        if keys[pygame.K_d]:
                            K_D=0
                            attack_p=7
                            self.original_image = pygame.image.load(f"마법사/wizard_{attack_count+attack_p}.png")
                        if keys[pygame.K_a]:
                            attack_p=2
                            self.original_image = pygame.image.load(f"마법사/wizard_{attack_count+attack_p}.png")
                        if keys[pygame.K_w]:
                            attack_p=1
                            self.original_image = pygame.image.load(f"마법사/wizard_{1+attack_p}.png")
                        if keys[pygame.K_s]:
                            attack_p=0
                            self.original_image = pygame.image.load(f"마법사/wizard_{1+attack_p}.png")
                    if job==2:
                        self.image = pygame.transform.scale(self.original_image, (40, 60))
                        self.rect = self.image.get_rect()
                        self.rect.x = player_pos[0]-17*4/3
                        self.rect.y = player_pos[1]-27.5*4/3
            class heart(pygame.sprite.Sprite):
                def __init__(self,d_x):
                    global job,frame_count_green_heart2,frame_count_green_heart
                    super().__init__()
                    self.original_image = pygame.image.load("heart.png")
                    if job == 3 and (frame_count_green_heart2 > -47 or frame_count_green_heart > -47):
                        self.original_image = pygame.image.load("green_heart.png")
                    frame_count_green_heart2+=1
                    frame_count_green_heart+=1
                    if frame_count_green_heart2 == -36:
                        frame_count_green_heart2=-51
                        frame_count_green_heart=-51
                    self.image = pygame.transform.scale(self.original_image, (25, 25))
                    self.rect = self.image.get_rect()
                    self.rect.x = int(WIDTH*39/40-d_x)
                    self.rect.y = int(30)
            class arrow(pygame.sprite.Sprite):
                def __init__(self,x,y,Angle):
                    super().__init__()
                    if job2!=1:
                        self.original_image = pygame.image.load("아처/arrow.png")
                    if job2==2:
                        self.original_image = pygame.image.load("아처/arrow_magic.png")
                    if job2!=1:
                        mouse_pos = [pygame.mouse.get_pos()[0],pygame.mouse.get_pos()[1]]
                        self.original_image = pygame.transform.rotate(self.original_image, Angle)
                        self.image = pygame.transform.scale(self.original_image, (32*Arrow_RADIUS, 32*Arrow_RADIUS))
                        self.rect = self.image.get_rect()
                        self.rect.x = x-16*Arrow_RADIUS
                        self.rect.y = y-16*Arrow_RADIUS
                def rotate(self,x,y):
                    global job,job2,Monsters,Arrows,sound_onoff
                    if job2!=1:
                        self.original_image = pygame.image.load("아처/arrow.png")
                    if job==0 and job2==2:
                        mouse_pos = [pygame.mouse.get_pos()[0],pygame.mouse.get_pos()[1]]
                        for Arrow in Arrows:
                            if len(Monsters) > Arrows.index(Arrow):
                                mouse_pos = Monsters[Arrows.index(Arrow)]['pos']
                            Angle=math.atan2(mouse_pos[0]-Arrow['pos'][0],mouse_pos[1]-Arrow['pos'][1])/ math.pi * 180
                            Arrow['Angle']=Angle
                    if job2==1:
                        for Arrow in Arrows:
                            if Arrow['pos'][1] > HEIGHT or Arrow['pos'][1] < -20 or Arrow['pos'][0] > WIDTH or Arrow['pos'][0] < 0:
                                arrow_bounce.play()
                                if sound_onoff==0:
                                    arrow_bounce.stop()
                            if Arrow['pos'][0] > WIDTH or Arrow['pos'][0] < 0:
                                arrow_bounce.play()
                                if sound_onoff==0:
                                    arrow_bounce.stop()
                                Arrow['dir'][0]*=-1
                                Arrow['Angle']=-Arrow['Angle']
                                Arrow['count_V']+=1
                                if Arrow['count_V'] > 5 and Arrows.count(Arrow) > 0:
                                    Arrow['count_V']=0
                                    Arrows.remove(Arrow)
                            if Arrow['pos'][1] > HEIGHT or Arrow['pos'][1] < -20:
                                Arrow['dir'][1]*=-1
                                Arrow['Angle']=180-Arrow['Angle']
                                Arrow['count_V']+=1
                                if Arrow['count_V'] > 5 and Arrows.count(Arrow) > 0:
                                    Arrow['count_V']=0
                                    Arrows.remove(Arrow)
            def Heal():
                global job,job2,count_h,frame_count_heart2,frame_count_green_heart2,heal,hp3,hp2,hp1,hp4,hp5,hp6,hp7,hp8,hp9,hp10,H_list,hp_group,Pcolor,Pcolors,screen,frame_count_green_heart,bgcolor
                if job2 != job or job == 3:
                    count_h-=1
                    frame_count_green_heart2=-51
                    frame_count_heart2=-51
                    frame_count_heart=-51
                    if count_h < -14+7*int(job2 == job):
                        count_h = -14+7*int(job2 == job)
                    else:
                        heal=1
                    d_x=20
                    hp3=heart(d_x)
                    d_x=50
                    hp2=heart(d_x)
                    d_x=80
                    hp1=heart(d_x)
                    d_x=110
                    hp4=heart(d_x)
                    d_x=140
                    hp5=heart(d_x)
                    d_x=170
                    hp6=heart(d_x)
                    d_x=200
                    hp7=heart(d_x)
                    d_x=230
                    hp8=heart(d_x)
                    d_x=260
                    hp9=heart(d_x)
                    d_x=290
                    hp10=heart(d_x)
                    d_x=320
                    hp11=heart(d_x)
                    d_x=350
                    hp12=heart(d_x)
                    d_x=380
                    hp13=heart(d_x)
                    d_x=410
                    hp14=heart(d_x)
                    d_x=440
                    hp15=heart(d_x)
                    H_list=[hp3,hp2,hp1,hp4,hp5,hp6,hp7,hp8,hp9,hp10,hp11,hp12,hp13,hp14,hp15]
                    for H in H_list[1-count_h:]:
                        H_list.remove(H)
                    hp_group = pygame.sprite.Group()
                    for H in H_list:
                        hp_group.add(H)
            count_Magic_USE2=0
            Monster_HP=1
            def spawn_Monster(Monster_HP):
                angle = random.uniform(0, 2 * math.pi)
                x = WIDTH // 2 + math.cos(angle) * (WIDTH // 2 + 150)
                y = HEIGHT // 2 + math.sin(angle) * (HEIGHT // 2 + 150)
                dx = player_pos[0] - x
                dy = player_pos[1] - y
                dist = math.hypot(dx, dy)
                if dist==0:
                    dx *= dist
                    dy *= dist
                else:
                    dx /= dist
                    dy /= dist
                Monsters.append({'pos': [x, y], 'dir': [dx, dy], 'angle':[angle], 'HP':Monster_HP, 'once':0, 'dv': [1,1],'count_stop':0})
            
            def spawn_Arrow():
                global Arrow_ON2
                mouse_pos = [pygame.mouse.get_pos()[0],pygame.mouse.get_pos()[1]]
                if job2 != 2 or job != 0:
                    dx = - player_pos[0] + mouse_pos[0]
                    dy = - player_pos[1] + mouse_pos[1]
                    dist = math.hypot(dx, dy)
                    if dist==0:
                        dx *= dist
                        dy *= dist
                    else:
                        dx /= dist
                        dy /= dist
                    Angle=math.atan2(mouse_pos[0] - player_pos[0],mouse_pos[1] - player_pos[1])/ math.pi * 180
                    rx = dx * math.cos(Angle) - dy * math.sin(Angle)
                    ry = dx * math.sin(Angle) + dy * math.cos(Angle)
                    dist = math.hypot(rx, ry)
                    if dist==0:
                        rx *= dist
                        ry *= dist
                    else:
                        rx /= dist
                        ry /= dist
                    count_V=0
                    Arrows.append({'pos': [player_pos[0], player_pos[1]], 'dir': [dx, dy], 'Angle':Angle,'r':[rx,ry],'count_V':count_V})
                    if Arrow_ON2 and job != job2:
                        dx2 = - player_pos[0] + mouse_pos[0] - 30*dx
                        dy2 = - player_pos[1] + mouse_pos[1] + 30*dy
                        dist = math.hypot(dx2, dy2)
                        if dist==0:
                            dx2 *= dist
                            dy2 *= dist
                        else:
                            dx2 /= dist
                            dy2 /= dist
                        Angle=math.atan2(mouse_pos[0] - player_pos[0],mouse_pos[1] - player_pos[1])/ math.pi * 180
                        rx = dx2 * math.cos(Angle) - dy2 * math.sin(Angle)
                        ry = dx2 * math.sin(Angle) + dy2 * math.cos(Angle)
                        dist = math.hypot(rx, ry)
                        rx /= dist
                        ry /= dist
                        Arrows.append({'pos': [player_pos[0], player_pos[1]], 'dir': [dx2, dy2], 'Angle':Angle,'r':[rx,ry],'count_V':count_V})
                        dx3 = - player_pos[0] + mouse_pos[0] + 30*dx
                        dy3 = - player_pos[1] + mouse_pos[1] - 30*dy
                        dist = math.hypot(dx3, dy3)
                        if dist==0:
                            dx3 *= dist
                            dy3 *= dist
                        else:
                            dx3 /= dist
                            dy3 /= dist
                        Angle=math.atan2(mouse_pos[0] - player_pos[0],mouse_pos[1] - player_pos[1])/ math.pi * 180
                        rx = dx3 * math.cos(Angle) - dy3 * math.sin(Angle)
                        ry = dx3 * math.sin(Angle) + dy3 * math.cos(Angle)
                        dist = math.hypot(rx, ry)
                        rx /= dist
                        ry /= dist
                        Arrows.append({'pos': [player_pos[0], player_pos[1]], 'dir': [dx3, dy3], 'Angle':Angle,'r':[rx,ry],'count_V':count_V})
                if job2 == 2 and job == 0:
                    dx = - player_pos[0] + mouse_pos[0]
                    dy = - player_pos[1] + mouse_pos[1]
                    dist = math.hypot(dx, dy)
                    if dist==0:
                        dx *= dist
                        dy *= dist
                    else:
                        dx /= dist
                        dy /= dist
                    Angle=math.atan2(mouse_pos[0] - player_pos[0],mouse_pos[1] - player_pos[1])/ math.pi * 180
                    rx = dx * math.cos(Angle) - dy * math.sin(Angle)
                    ry = dx * math.sin(Angle) + dy * math.cos(Angle)
                    dist = math.hypot(rx, ry)
                    rx /= dist
                    ry /= dist
                    Arrows.append({'pos': [player_pos[0], player_pos[1]], 'dir': [dx, dy], 'Angle':Angle,'r':[rx,ry]})
            def spawn_Sword():
                global job2,s_count,sound_onoff,sword_sound
                Sword_sound.play()
                if sound_onoff==0:
                    Sword_sound.stop()
                mouse_pos = [pygame.mouse.get_pos()[0],pygame.mouse.get_pos()[1]]
                if job2==3:
                    for angle_rad in range(-188,189,2):
                        dx = - player_pos[0] + mouse_pos[0]
                        dy = - player_pos[1] + mouse_pos[1]
                        rx=dx * math.cos(angle_rad/60) - dy * math.sin(angle_rad/60)
                        ry=dx * math.sin(angle_rad/60) + dy * math.cos(angle_rad/60)
                        dist = math.hypot(rx, ry)
                        if dist==0:
                            rx *= dist
                            ry *= dist
                        else:
                            rx /= dist
                            ry /= dist
                        Swords.append({'pos': [player_pos[0], player_pos[1]], 'dir': [rx, ry]})
                if job2!=0 and job2!=3:
                    for angle_rad in range(-120,121,1+2*int(job2==2)):
                        dx = - player_pos[0] + mouse_pos[0]
                        dy = - player_pos[1] + mouse_pos[1]
                        rx=dx * math.cos(angle_rad/120) - dy * math.sin(angle_rad/120)
                        ry=dx * math.sin(angle_rad/120) + dy * math.cos(angle_rad/120)
                        dist = math.hypot(rx, ry)
                        if dist==0:
                            rx *= dist
                            ry *= dist
                        else:
                            rx /= dist
                            ry /= dist
                        if job2==2:
                            Swords.append({'pos': [player_pos[0], player_pos[1]], 'dir': [-rx, -ry]})
                        Swords.append({'pos': [player_pos[0], player_pos[1]], 'dir': [rx, ry]})        
                if job2==0:
                    for angle_rad in range(-90,90,4):
                        for A in range(0,4):
                            dx = - player_pos[0] + mouse_pos[0]
                            dy = - player_pos[1] + mouse_pos[1]
                            rx=dx * math.cos((angle_rad+280*A)/180) - dy * math.sin((angle_rad+280*A)/180)
                            ry=dx * math.sin((angle_rad+280*A)/180) + dy * math.cos((angle_rad+280*A)/180)
                            dist = math.hypot(rx, ry)
                            if dist==0:
                                rx *= dist
                                ry *= dist
                            else:
                                rx /= dist
                                ry /= dist
                            Swords.append({'pos': [player_pos[0]+200*rx, player_pos[1]+200*ry], 'dir': [-rx, -ry]})
            def spawn_Magic():
                global Magic_USE2,r,wow,Magics,job2,player_pos,sound_onoff,Magic_sound,wow,count_dot
                Magic_sound.play()
                if sound_onoff==0:
                    Magic_sound.stop()
                r=random.randint(1,250)
                if job2 == 0:
                    if r//100 == 0:
                        wow=0
                    if r//100 == 1:
                        wow=0
                    if r//100 == 2:
                        wow=1
                        count_dot=1
                mouse_pos = [pygame.mouse.get_pos()[0],pygame.mouse.get_pos()[1]]
                dx = - player_pos[0] + mouse_pos[0]
                dy = - player_pos[1] + mouse_pos[1]
                dist = math.hypot(dx, dy)
                if dist==0:
                    dx *= dist
                    dy *= dist
                else:
                    dx /= dist
                    dy /= dist
                Magics.append({'pos': [player_pos[0], player_pos[1]], 'dir': [dx, dy],'count_magic_time':0,'plma':0})
                if job2 == 1:
                    Magics.append({'pos': [player_pos[0], player_pos[1]], 'dir': [-dy, dx],'count_magic_time':0,'plma':1})
                    Magics.append({'pos': [player_pos[0], player_pos[1]], 'dir': [dy, -dx],'count_magic_time':0,'plma':0})
                    Magics.append({'pos': [player_pos[0], player_pos[1]], 'dir': [-dx, -dy],'count_magic_time':0,'plma':1})
            def spawn_icicle():
                global icicle_skill2,frame_count_skill3,sound_onoff,icicle_SPEED,icicles_sound,icicles_sound2,icicles_sound3,player_pos
                mouse_pos = [pygame.mouse.get_pos()[0],pygame.mouse.get_pos()[1]]
                dx = - player_pos[0] + mouse_pos[0]
                dy = - player_pos[1] + mouse_pos[1]
                dist = math.hypot(dx, dy)
                if dist==0:
                    dx *= dist
                    dy *= dist
                else:
                    dx /= dist
                    dy /= dist
                if job == job2:
                    icicles_sound3.play()
                    if sound_onoff==0:
                        icicles_sound.stop()
                    icicles.append({'pos': [player_pos[0], player_pos[1]], 'dir': [dx, dy],'speed':random.randint(40,80)/8,'size':random.randint(5,12),'color':(random.randint(0,2)*120, random.randint(0,2)*120, random.randint(0,2)*120)})
                if job2 == 2:
                    icicles_sound.play()
                    if sound_onoff==0:
                        icicles_sound.stop()
                    icicles.append({'pos': [player_pos[0]+100*math.cos(frame_count_skill3/60), player_pos[1]+100*math.sin(frame_count_skill3/60)], 'dir': [dx, dy],'speed':random.randint(40,80)/8,'size':random.randint(5,12),'color':(random.randint(0,2)*120, random.randint(0,2)*120, random.randint(0,2)*120)})
                    icicles.append({'pos': [player_pos[0]+100*math.sin(frame_count_skill3/60), player_pos[1]+100*math.cos(frame_count_skill3/60)], 'dir': [dx, dy],'speed':random.randint(40,80)/8,'size':random.randint(5,12),'color':(random.randint(0,2)*120, random.randint(0,2)*120, random.randint(0,2)*120)})
                    icicles.append({'pos': [player_pos[0]+100*math.cos(frame_count_skill3/60), player_pos[1]-100*math.sin(frame_count_skill3/60)], 'dir': [dx, dy],'speed':random.randint(40,80)/8,'size':random.randint(5,12),'color':(random.randint(0,2)*120, random.randint(0,2)*120, random.randint(0,2)*120)})
                    icicles.append({'pos': [player_pos[0]+100*math.sin(frame_count_skill3/60), player_pos[1]-100*math.cos(frame_count_skill3/60)], 'dir': [dx, dy],'speed':random.randint(40,80)/8,'size':random.randint(5,12),'color':(random.randint(0,2)*120, random.randint(0,2)*120, random.randint(0,2)*120)})
                if job2==1:
                    icicles_sound.play()
                    icicles_sound2.play()
                    if sound_onoff==0:
                        icicles_sound.stop()
                        icicles_sound2.stop()
                    for angle_rad in range(-90,91):
                        dx = - player_pos[0] + mouse_pos[0]
                        dy = - player_pos[1] + mouse_pos[1]
                        icicle_skill2+=1
                        rx=dx * math.cos((angle_rad)/(60-32*int(icicle_skill2<=360))) - dy * math.sin((angle_rad)/(60-32*int(icicle_skill2<=360)))
                        ry=dx * math.sin((angle_rad)/(60-32*int(icicle_skill2<=360))) + dy * math.cos((angle_rad)/(60-32*int(icicle_skill2<=360)))
                        dist = math.hypot(rx, ry)
                        if dist==0:
                            rx *= dist
                            ry *= dist
                        else:
                            rx /= dist
                            ry /= dist
                        icicles.append({'pos': [player_pos[0], player_pos[1]], 'dir': [rx, ry]})
                if job2 == 0:
                    icicles_sound.play()
                    icicles_sound2.play()
                    if sound_onoff==0:
                        icicles_sound.stop()
                        icicles_sound2.stop()
                    dx = - player_pos[0] + mouse_pos[0]
                    dy = - player_pos[1] + mouse_pos[1]
                    dist = math.hypot(dx, dy)
                    if dist==0:
                        dx *= dist
                        dy *= dist
                    else:
                        dx /= dist
                        dy /= dist
                    icicles.append({'pos': [player_pos[0], player_pos[1]], 'dir': [dx, dy]})
                    if icicle_ON3:
                        dx2 = - player_pos[0] + mouse_pos[0] - 30*dx
                        dy2 = - player_pos[1] + mouse_pos[1] + 30*dy
                        dist = math.hypot(dx2, dy2)
                        if dist==0:
                            dx2 *= dist
                            dy2 *= dist
                        else:
                            dx2 /= dist
                            dy2 /= dist
                        icicles.append({'pos': [player_pos[0], player_pos[1]], 'dir': [dx2, dy2]})
                        dx3 = - player_pos[0] + mouse_pos[0] + 30*dx
                        dy3 = - player_pos[1] + mouse_pos[1] - 30*dy
                        dist = math.hypot(dx3, dy3)
                        if dist==0:
                            dx3 *= dist
                            dy3 *= dist
                        else:
                            dx3 /= dist
                            dy3 /= dist
                        icicles.append({'pos': [player_pos[0], player_pos[1]], 'dir': [dx3, dy3]})
                        dx4 = - player_pos[0] + mouse_pos[0] + 60*dx
                        dy4 = - player_pos[1] + mouse_pos[1] - 60*dy
                        dist = math.hypot(dx4, dy4)
                        if dist==0:
                            dx4 *= dist
                            dy4 *= dist
                        else:
                            dx4 /= dist
                            dy4 /= dist
                        icicles.append({'pos': [player_pos[0], player_pos[1]], 'dir': [dx4, dy4]})
                        dx5 = - player_pos[0] + mouse_pos[0] - 60*dx
                        dy5 = - player_pos[1] + mouse_pos[1] + 60*dy
                        dist = math.hypot(dx5, dy5)
                        if dist==0:
                            dx5 *= dist
                            dy5 *= dist
                        else:
                            dx5 /= dist
                            dy5 /= dist
                        icicles.append({'pos': [player_pos[0], player_pos[1]], 'dir': [dx5, dy5]})

            def move_player(keys):
                if keys[pygame.K_a]:
                    if keys[pygame.K_s]:
                        player_pos[0] += player_speed/4*2**(1/2)
                        player_pos[1] -= player_speed/4*2**(1/2)
                        if keys[pygame.K_d]:
                            player_pos[0] -= player_speed/4*2**(1/2)
                            player_pos[1] += player_speed/4*2**(1/2)
                    if keys[pygame.K_w]:
                        player_pos[0] += player_speed/4*2**(1/2)
                        player_pos[1] += player_speed/4*2**(1/2)
                        if keys[pygame.K_d]:
                            player_pos[0] -= player_speed/4*2**(1/2)
                            player_pos[1] -= player_speed/4*2**(1/2)
                    if keys[pygame.K_s] and keys[pygame.K_w]:
                        player_pos[0] -= player_speed/2*2**(1/2)
                    player_pos[0] -= player_speed
                if keys[pygame.K_d]:
                    if keys[pygame.K_s]:
                        player_pos[0] -= player_speed/4*2**(1/2)
                        player_pos[1] -= player_speed/4*2**(1/2)
                        if keys[pygame.K_a]:
                            player_pos[0] += player_speed/4*2**(1/2)
                            player_pos[1] += player_speed/4*2**(1/2)
                    if keys[pygame.K_w]:
                        player_pos[0] -= player_speed/4*2**(1/2)
                        player_pos[1] += player_speed/4*2**(1/2)
                        if keys[pygame.K_a]:
                            player_pos[0] += player_speed/4*2**(1/2)
                            player_pos[1] -= player_speed/4*2**(1/2)
                    if keys[pygame.K_s] and keys[pygame.K_w]:
                            player_pos[0] += player_speed/2*2**(1/2)
                    player_pos[0] += player_speed
                if keys[pygame.K_w]:
                    player_pos[1] -= player_speed
                if keys[pygame.K_s]:
                    player_pos[1] += player_speed

            def move_Monsters():
                for Monster in Monsters:
                    dx = player_pos[0] - Monster['pos'][0]
                    dy = player_pos[1] - Monster['pos'][1]
                    dist = math.hypot(dx, dy)
                    if dist==0:
                        dx *= dist
                        dy *= dist
                    else:
                        dx /= dist
                        dy /= dist
                    Monster['dir'][0]=dx
                    Monster['dir'][1]=dy
                    Monster['pos'][0] += Monster['dir'][0] * Monster_SPEED * Monster['dv'][0]
                    Monster['pos'][1] += Monster['dir'][1] * Monster_SPEED * Monster['dv'][1]

            def move_Arrows():
                global Arrow_SPEED
                for Arrow in Arrows:
                    dx = Arrow['dir'][0]
                    dy = Arrow['dir'][1]
                    if job == 0 and job2 == 2:
                        for Arrow in Arrows:
                            if len(Monsters) == 0:
                                dx = 0
                                dy = 0
                            if len(Monsters) > Arrows.index(Arrow):
                                Monster = Monsters[Arrows.index(Arrow)]
                                dx = -Arrow['pos'][0]+Monster['pos'][0]
                                dy = -Arrow['pos'][1]+Monster['pos'][1]
                                dist = math.hypot(dx, dy)
                                if dist==0:
                                    dx *= dist
                                    dy *= dist
                                else:
                                    dx /= dist
                                    dy /= dist
                    Arrow['dir'][0]=dx
                    Arrow['dir'][1]=dy
                    Arrow['pos'][0] += Arrow['dir'][0] * Arrow_SPEED
                    Arrow['pos'][1] += Arrow['dir'][1] * Arrow_SPEED

            def move_icicles():
                global Monsters,icicles,sound_onoff,job2,WIDTH,HEIGHT,player_pos
                for icicle in icicles:
                    mouse_pos = player_pos
                    dx = icicle['dir'][0]
                    dy = icicle['dir'][1]
                    if job2 == 2:
                        if len(Monsters) > 0:
                            M=[]
                            for Mon in Monsters:
                                M.append(math.hypot(Mon['pos'][0]-mouse_pos[0],Mon['pos'][1]-mouse_pos[1]))
                            Monster = Monsters[M.index(min(M))]
                            dx = -icicle['pos'][0]+Monster['pos'][0]
                            dy = -icicle['pos'][1]+Monster['pos'][1]
                            dist = math.hypot(dx, dy)
                            if dist==0:
                                dx *= dist
                                dy *= dist
                            else:
                                dx /= dist
                                dy /= dist
                    icicle['dir'][0]=dx
                    icicle['dir'][1]=dy
                    if job2 != 2:
                        icicle['pos'][0] += icicle['dir'][0] * icicle_SPEED
                        icicle['pos'][1] += icicle['dir'][1] * icicle_SPEED
                    if job2 == 2:
                        if len(Monsters) > 0:
                            icicle['pos'][0] += icicle['dir'][0] * icicle['speed']
                            icicle['pos'][1] += icicle['dir'][1] * icicle['speed']
                        

            def move_Swords():
                global Sword_SPEED
                if job2 == 0 and Sword2:
                    Sword_SPEED=20*2
                if job2 == 0 and Sword2!=1:
                    Sword_SPEED=10*2
                for Sword in Swords:
                    mouse_pos = Sword['pos']
                    dx = Sword['dir'][0]
                    dy = Sword['dir'][1]
                    dist = math.hypot(dx, dy)
                    if dist==0:
                        dx *= dist
                        dy *= dist
                    else:
                        dx /= dist
                        dy /= dist
                    Sword['dir'][0]=dx
                    Sword['dir'][1]=dy
                    Sword['pos'][0] += Sword['dir'][0] * Sword_SPEED
                    Sword['pos'][1] += Sword['dir'][1] * Sword_SPEED

            def move_Magics():
                global frame_count_skill,player_pos,Magics,Magic_SPEED,job2
                for Magic in Magics:
                    mouse_pos = Magic['pos']
                    dx = Magic['dir'][0]
                    dy = Magic['dir'][1]
                    dist = math.hypot(dx, dy)
                    if job == 2 and job2 == 1:
                        if Magic['count_magic_time'] > 10:
                            if len(Monsters)*4 > len(Magics):
                                M=[]
                                for Mon in Monsters:
                                    M.append(math.hypot(Mon['pos'][0]-Magic['pos'][0],Mon['pos'][1]-Magic['pos'][1]))
                                Monster = Monsters[M.index(min(M))]
                                dx = -Magic['pos'][0]+Monster['pos'][0]
                                dy = -Magic['pos'][1]+Monster['pos'][1]
                                dist = math.hypot(dx, dy)
                                if dist==0:
                                    dx *= dist
                                    dy *= dist
                                else:
                                    dx /= dist
                                    dy /= dist
                                Magic['count_magic_time']=0
                        else:
                            Magic['count_magic_time']+=1
                    if dist==0:
                        dx *= dist
                        dy *= dist
                    else:
                        dx /= dist
                        dy /= dist
                    Magic['dir'][0]=dx
                    Magic['dir'][1]=dy
                    if job2 == 3:
                        if frame_count_skill > 49:
                            dx = (player_pos[0] - mouse_pos[0])/math.hypot(player_pos[0] - mouse_pos[0], player_pos[1] - mouse_pos[1])
                            dy = (player_pos[1] - mouse_pos[1])/math.hypot(player_pos[0] - mouse_pos[0], player_pos[1] - mouse_pos[1])
                            Magic['dir'][0]=dx
                            Magic['dir'][1]=dy
                    Magic['pos'][0] += dx * Magic_SPEED
                    Magic['pos'][1] += dy * Magic_SPEED
            def check_collision_MM():
                global frame_count_skill2,Magic_USE2,count_Magic_USE2,text_surface,MP,count_K,Monsters,show,count_dot,wow,count_h,hp1,hp2,hp3,hp4,hp5,hp6,hp7,hp8,hp9,hp10,hp_group,heal,sound_onoff,Magic_hit_sound
                if Magic_USE2:
                    count_Magic_USE2+=2
                    if count_Magic_USE2==1200:
                        count_Magic_USE2=0
                        Magic_USE2=0
                for Magic in Magics:
                    for Monster in Monsters:
                        dx = Monster['pos'][0] - Magic['pos'][0]
                        dy = Monster['pos'][1] - Magic['pos'][1]
                        if math.hypot(dx, dy) <= (Monster_RADIUS+Magic_RADIUS+Magic_RADIUS*16/3*(1-int(job2==1))*(Magic_USE2+int(job2 == 3 and Magic_USE2)))*(1+int(job2 == 1)+int(job2==3 and Magic_USE2)):
                            if job2 == 1:
                                Monster['HP']-=2+damage
                                Magic_hit_sound.play()
                                if sound_onoff==0:
                                    Magic_hit_sound.stop()
                                if Magics.count(Magic) > Magic_USE2*4:
                                    Monster['HP']-=1
                                    M=[]
                                    for Mon in Magics:
                                        M.append(math.hypot(Mon['pos'][0]-Monster['pos'][0],Mon['pos'][1]-Monster['pos'][1]))
                                    Magics.pop(M.index(min(M)))
                        if math.hypot(dx, dy) <= (Monster_RADIUS+Magic_RADIUS+Magic_RADIUS*16/3*(1-int(job2==1)+int(job2==0 and wow == 1 and Magic_USE2)*0.75)*(Magic_USE2+int(job2 == 3 and Magic_USE2)))*(1+wow*(1+4.5*(1-Magic_USE2))+int(job2 == 1)):
                            Monster['once']=1
                            if Monster['HP']>0:
                                if job2 == 0:
                                    if r//100 == 0:
                                        wow=0
                                        Monster['dv'][0]=0.4
                                        Monster['dv'][1]=0.4
                                        count_dot=0
                                    if r//100 == 1:
                                        wow=0
                                        count_dot=1
                                    if r//100 == 2:
                                        wow=1
                                        Monster['dv'][0]=0.1
                                        Monster['dv'][1]=0.1
                                        count_dot=2
                        if math.hypot(dx, dy) > (Monster_RADIUS+Magic_RADIUS+Magic_RADIUS*16/3*(1-int(job2==1)+int(job2==0 and wow == 1 and Magic_USE2)*0.75)*Magic_USE2)*(1+wow*(1+4.5*(1-Magic_USE2))+int(job2 == 1)):
                            if Monster['once']>0:
                                if job2 == 0:
                                    Magic_hit_sound2.play()
                                    if sound_onoff==0:
                                        Magic_hit_sound2.stop()
                                Monster['HP']-=(2+damage)*(1+count_dot)
                                Monster['once']=0
                        if Monster['HP']<=0:
                            if job2 == 3 or wow:
                                if wow == 1:
                                    Magic_hit_sound2.play()
                                    if sound_onoff==0:
                                        Magic_hit_sound2.stop()
                                Heal()
                            frame_count_skill2+=1*(1-Magic_USE2)
                            count_K+=1
                            Monsters.remove(Monster)
                            if Magic_USE2:
                                count_Magic_USE2-=36
            
            def check_collision_AM():
                global hp_group,damage,frame_count_skill2,count_K,Monsters,Monster_RADIUS,Arrows,Monster_RADIUS,Arrow_RADIUS,show,Arrow_bounce,count_h,hp1,hp2,hp3,hp4,hp5,hp6,hp7,hp8,hp9,hp10,Arrow_SPEED,heal,sound_onoff,Arrow_hit_sound
                for Arrow in Arrows:
                    for Monster in Monsters:
                        mouse_pos = Monster['pos']
                        dx = mouse_pos[0] - Arrow['pos'][0]
                        dy = mouse_pos[1] - Arrow['pos'][1]
                        if math.hypot(dx, dy) <= Monster_RADIUS+Arrow_RADIUS*4+(Monster_RADIUS*6)*int(job2==2):
                            Monster['once']=1
                        if math.hypot(dx, dy) <= 5+Monster_RADIUS+Arrow_RADIUS*4+(Monster_RADIUS*6)*int(job2==2):
                            Arrow_hit_sound.play()
                            if sound_onoff==0:
                                Arrow_hit_sound.stop()
                            if job2==2:
                                Monster['HP']-=Arrow_RADIUS+damage
                                Monster['once']=0
                                Arrow_bounce+=1
                                if Arrows.count(Arrow) != 0 and Arrow_bounce==5:
                                    Arrow_bounce=0
                                    Arrows.remove(Arrow)
                                    Arrow_SPEED=60
                        if math.hypot(dx, dy) > Monster_RADIUS+Arrow_RADIUS*4+(Monster_RADIUS*6)*int(job2==2):
                            if job2!=2:
                                if Monster['once']:
                                    Monster['HP']-=Arrow_RADIUS+damage
                                    Monster['once']=0
                                    if Arrows.count(Arrow) != 0 and job2==job:
                                        Arrows.remove(Arrow)
                                        Monster['HP']-=1
                        if Monster['HP']<=0:
                            if job == 0 and job2 == 3:
                                Heal()
                            Monsters.remove(Monster)
                            frame_count_skill2+=1
                            count_K+=1
            
            def check_collision_iM():
                global frame_count_skill2,count_K,Monsters,icicles,show
                for icicle in icicles:
                    for Monster in Monsters:
                        mouse_pos = Monster['pos']
                        dx = mouse_pos[0] - icicle['pos'][0]
                        dy = mouse_pos[1] - icicle['pos'][1]
                        if math.hypot(dx, dy) <= Monster_RADIUS+icicle_RADIUS*2+3*int(job2 != 2):
                            Monster['once']=1
                            if job2 == 2:
                                Monster['HP']-=1+damage
                                M=[]
                                for Mon in icicles:
                                    M.append(math.hypot(Mon['pos'][0]-Monster['pos'][0],Mon['pos'][1]-Monster['pos'][1]))
                                if len(M) > 0:
                                    if icicles.count(icicles[M.index(min(M))]) != 0:
                                        icicles[M.index(min(M))]['size']-=5
                                        if icicles[M.index(min(M))]['size'] <= 0:
                                            icicles.pop(M.index(min(M)))
                        if math.hypot(dx, dy) > Monster_RADIUS+icicle_RADIUS*2+3*int(job2 != 2):
                            if Monster['once']:
                                if job2 != 2:
                                    Monster['HP']-=1+damage
                                Monster['once']=0
                        if Monster['HP']<=0:
                            Monsters.remove(Monster)
                            if icicle_skill2>240 or job2 != 1:
                                frame_count_skill2+=1
                            count_K+=1

            def check_collision_SM():
                global frame_count_skill2,count_K,Monsters,show,skill2
                for Sword in Swords:
                    for Monster in Monsters:
                        mouse_pos = Monster['pos']
                        dx = mouse_pos[0] - Sword['pos'][0]
                        dy = mouse_pos[1] - Sword['pos'][1]
                        if math.hypot(dx, dy) < Monster_RADIUS+Sword_RADIUS:
                            Monster['once']=1
                        if math.hypot(dx, dy) > Monster_RADIUS+Sword_RADIUS:
                            if Monster['once']:
                                Monster['HP']-=1+damage//3
                                Monster['once']=0
                                if job2 == 3:
                                    Monster['count_stop']+=1
                                    if Monster['count_stop'] == 1:
                                        Monster['dv'][0]=0.1
                                        Monster['dv'][1]=0.1
                                    if Monster['count_stop'] > Monster['HP']//Monster['count_stop'] + 2:
                                        Monster['count_stop']=0
                                        Monster['HP']=0
                        if Monster['HP']<=0:
                            Monsters.remove(Monster)
                            frame_count_skill2+=1
                            count_K+=1

            def check_collision_PM():
                global count_h,d_x,Pcolor,screen,frame_count_heart,defense,hp10,hp9,hp8,hp7,hp6,hp5,hp4,hp3,hp2,hp1,hp_group,bgmusic,heat,bg_onoff
                for Monster in Monsters:
                    dx = Monster['pos'][0] - player_pos[0]
                    dy = Monster['pos'][1] - player_pos[1]
                    if math.hypot(dx, dy) < PLAYER_RADIUS + Monster_RADIUS-10:
                        Monster['HP']-=1+defense+Monster['HP']//6*int(job == 3 and count_h < -4)
                        if Monster['HP'] >= 0:
                            for _ in range(Monster['HP']+1):
                                count_h+=1
                                Monster['HP']-=1
                            d_x=20
                            hp3=heart(d_x)
                            d_x=50
                            hp2=heart(d_x)
                            d_x=80
                            hp1=heart(d_x)
                            d_x=110
                            hp4=heart(d_x)
                            d_x=140
                            hp5=heart(d_x)
                            d_x=170
                            hp6=heart(d_x)
                            d_x=200
                            hp7=heart(d_x)
                            d_x=230
                            hp8=heart(d_x)
                            d_x=260
                            hp9=heart(d_x)
                            d_x=290
                            hp10=heart(d_x)
                            d_x=320
                            hp11=heart(d_x)
                            d_x=350
                            hp12=heart(d_x)
                            d_x=380
                            hp13=heart(d_x)
                            d_x=410
                            hp14=heart(d_x)
                            d_x=440
                            hp15=heart(d_x)
                            H_list=[hp3,hp2,hp1,hp4,hp5,hp6,hp7,hp8,hp9,hp10,hp11,hp12,hp13,hp14,hp15]
                            for H in H_list[1-count_h:]:
                                H_list.remove(H)
                            hp_group = pygame.sprite.Group()
                            for H in H_list:
                                hp_group.add(H)
                            heat=1
                            if count_h == 0:
                                bgmusic.stop()
                                bgmusic = pygame.mixer.Sound("fastbgmusic.wav")
                                bgmusic.set_volume(0.25)
                                bgmusic.play(-1)
                                if bg_onoff==0:
                                    bgmusic.stop()
                            if count_h >= 1:
                                text_surface = font.render(" ", True, (155, 155, 155))
                                text_rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2))
                                screen.blit(text_surface, text_rect)
                                frame_count_heart=-51
                                return True
                            Monster['HP']=0
                    if Monster['HP']<=0:
                        Monsters.remove(Monster)
                return False
            font = pygame.font.Font("Sam3KRFont.ttf", 60)
            job=0
            job2=job
            second_job=0
            keys_a=0
            keys_d=0
            loop=1
            count_K=0
            besthit = int(open("besthit.txt").read().splitlines()[0])
            if besthit >= 350:
                count_K=350
            if count_K == 350:
                Monster_HP=5
                Monster_SPEED=2*2
                player_speed = 2.5*Monster_SPEED
            count_K_sub=0
            count_stop=0
            count_dot=0
            wow=0
            skip=0
            skip2=0
            Arrow_bounce=0
            arrows = arrow(-10, -10,0)
            Arrow_group = pygame.sprite.Group()
            Arrow_group.add(arrows)
            while loop:
                choose_group = pygame.sprite.Group()
                clock.tick(60)
                screen.fill((0, 0, 0))
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()
                    if event.type == pygame.KEYDOWN:
                        skip=1
                        if event.key == pygame.K_ESCAPE:
                            frame_count_delay=frame_count
                            while 1:
                                loop=0
                                screen.fill((0,0,0))
                                font = pygame.font.Font("Sam3KRFont.ttf", 80)
                                text_surface2 = font.render("일시 정지", True, (255, 255, 255))
                                font = pygame.font.Font("Sam3KRFont.ttf", 60)
                                text_surface = font.render("ESC:종료, space:계속" , True, (255, 255, 255))
                                font = pygame.font.Font("Sam3KRFont.ttf", 40)
                                text_surface3 = font.render("배경 음악 ON/OFF: 왼쪽 방향키, 스킬 사운드 ON/OFF: 오른쪽 방향키" , True, (255, 255, 255))
                                font = pygame.font.Font("Sam3KRFont.ttf", 60)
                                if bg_onoff:
                                    text_surface_onoff = font.render("{ 배경 음악 O }", True, (200, 255, 200))
                                else:
                                    text_surface_onoff = font.render("{ 배경 음악 X }", True, (255, 200, 200))
                                if sound_onoff:
                                    text_surface_onoff2 = font.render("{ 스킬 사운드 O }", True, (200, 255, 200))
                                else:
                                    text_surface_onoff2 = font.render("{ 스킬 사운드 X }", True, (255, 200, 200))
                                besthit = int(open("besthit.txt").read().splitlines()[0])
                                if besthit < count_K-1:
                                    f = open("besthit.txt",'w')
                                    f.write(str(count_K-1))
                                    f.close()
                                    besthit = int(open("besthit.txt").read().splitlines()[0])
                                text_surface_sub = font.render(("LEVEL:"+str(f"{Monster_HP:} ")+" KILL:"+str(f"{count_K-1:4d}")), True, (255, 255, 255))
                                if count_K-1 < 0:
                                    text_surface_sub = font.render(("LEVEL:"+str(f"{Monster_HP:} ")+" KILL:"+str(f"{count_K:4d}")), True, (255, 255, 255))
                                text_surface_sub2 = font.render(("BEST KILL:"+str(f"{besthit:4d}")), True, (255, 255, 255))
                                text_rect0 = text_surface3.get_rect(center=(WIDTH //2, HEIGHT // 2+200))
                                screen.blit(text_surface3, text_rect0)
                                text_rect_onoff = text_surface_onoff.get_rect(center=(WIDTH //2, HEIGHT // 2+300))
                                screen.blit(text_surface_onoff, text_rect_onoff)
                                text_rect_onoff2 = text_surface_onoff2.get_rect(center=(WIDTH //2, HEIGHT // 2+400))
                                screen.blit(text_surface_onoff2, text_rect_onoff2)
                                text_rect3 = text_surface_sub2.get_rect(center=(WIDTH //2, HEIGHT // 2+100))
                                screen.blit(text_surface_sub2, text_rect3)
                                text_rect2 = text_surface_sub.get_rect(center=(WIDTH // 2, 100))
                                screen.blit(text_surface_sub, text_rect2)
                                text_rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2))
                                screen.blit(text_surface, text_rect)
                                text_rect4 = text_surface2.get_rect(center=(WIDTH // 2, HEIGHT // 2-100))
                                screen.blit(text_surface2, text_rect4)
                                pygame.display.flip()
                                for event in pygame.event.get():
                                    if event.type == pygame.KEYDOWN:
                                        if event.key == pygame.K_SPACE:
                                            loop=1
                                            break
                                        if event.key == pygame.K_ESCAPE:
                                            pygame.quit()
                                            sys.exit()
                                        if event.key == pygame.K_LEFT:
                                            bg_onoff = 1-bg_onoff
                                            if bg_onoff==0:
                                                bgmusic.stop()
                                            if bg_onoff:
                                                bgmusic.play(-1)
                                        if event.key == pygame.K_RIGHT:
                                            sound_onoff = 1-sound_onoff
                                if loop:
                                    break
                        if event.key == pygame.K_LEFT:
                            if job == 0:
                                job=3+1
                            job-=1
                        if event.key == pygame.K_RIGHT:
                            if job == 3:
                                job=0-1
                            job+=1
                    if frame_count > frame_count_delay + 20:
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_SPACE:
                                font = pygame.font.Font("Sam3KRFont.ttf", 50)
                    if frame_count > frame_count_delay + 60:
                        if event.type == pygame.KEYUP:
                            if event.key == pygame.K_SPACE:
                                Pcolor = Pcolors[job]
                                job2=job
                                font = pygame.font.Font("Sam3KRFont.ttf", 60)
                                loop=0
                                count_h=-4
                                d_x=20
                                hp3=heart(d_x)
                                d_x=50
                                hp2=heart(d_x)
                                d_x=80
                                hp1=heart(d_x)
                                d_x=110
                                hp4=heart(d_x)
                                d_x=140
                                hp5=heart(d_x)
                                d_x=170
                                hp6=heart(d_x)
                                d_x=200
                                hp7=heart(d_x)
                                d_x=230
                                hp8=heart(d_x)
                                d_x=260
                                hp9=heart(d_x)
                                d_x=290
                                hp10=heart(d_x)
                                d_x=320
                                hp11=heart(d_x)
                                d_x=350
                                hp12=heart(d_x)
                                d_x=380
                                hp13=heart(d_x)
                                d_x=410
                                hp14=heart(d_x)
                                d_x=440
                                hp15=heart(d_x)
                                H_list=[hp3,hp2,hp1,hp4,hp5,hp6,hp7,hp8,hp9,hp10,hp11,hp12,hp13,hp14,hp15]
                                for H in H_list[1-count_h:]:
                                    H_list.remove(H)
                                hp_group = pygame.sprite.Group()
                                for H in H_list:
                                    hp_group.add(H)
                frame_count+=2
                if frame_count/360 < 0.5:
                    text_surfaceL = font.render('', True, (0,0,0))
                    text_surfaceR = font.render('', True, (0,0,0))
                    text_surface = font.render("RPG게임에 오신것을 환영합니다.", True, (255-180+frame_count, 255-180+frame_count, 255-180+frame_count)) #페이드 인
                elif frame_count/360 < 1:
                    text_surface = font.render("RPG게임에 오신것을 환영합니다.", True, (255+180-frame_count, 255+180-frame_count, 255+180-frame_count)) #페이드 아웃
                elif frame_count/360 < 1.7:
                    text_surface = font.render("직업을 선택해 주세요.", True, (abs(-360+frame_count), abs(-360+frame_count), abs(-360+frame_count)))
                if frame_count/360 > 1.7 or skip:
                    player_pos=[WIDTH//2+0.1,HEIGHT//2-0.1]
                    if job == 0:
                        choose = Player(job,1)
                        choose_group.add(choose)
                        text_surfaceL = font.render('<   ', True, (255, 255, 255))
                        text_surfaceR = font.render('   >', True, (255, 255, 255))
                        text_surface = font.render(jobs[job], True, (255, 255, 255))
                    if job == 1:
                        choose = Player(job,1)
                        choose_group.add(choose)
                        text_surfaceL = font.render('<   ', True, (155, 0, 0))
                        text_surfaceR = font.render('   >', True, (155, 0, 0))
                        text_surface = font.render(jobs[job], True, (155, 0, 0))
                    if job == 2:
                        choose = Player(job,1)
                        choose_group.add(choose)
                        text_surfaceL = font.render('<   ', True, (50, 50, 155))
                        text_surfaceR = font.render('   >', True, (50, 50, 155))
                        text_surface = font.render(jobs[job], True, (50, 50, 155))
                    if job == 3:
                        choose = Player(job,1)
                        choose_group.add(choose)
                        text_surfaceL = font.render('<   ', True, (0, 155, 0))
                        text_surfaceR = font.render('   >', True, (0, 155, 0))
                        text_surface = font.render(jobs[job], True, (0, 155, 0))
                text_rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2+300))
                text_rectL = text_surfaceL.get_rect(center=(WIDTH // 2-80, HEIGHT // 2+300))
                text_rectR = text_surfaceR.get_rect(center=(WIDTH // 2+80, HEIGHT // 2+300))
                screen.blit(text_surface, text_rect)
                screen.blit(text_surfaceL, text_rectL)
                screen.blit(text_surfaceR, text_rectR)
                choose_group.draw(screen)
                choose_group.update()
                pygame.display.flip()
            frame_count=0
            s_count=0
            frame_count_skill=-1
            if job == 3:
                icicles_sound = pygame.mixer.Sound("magic_sound.wav")
                icicles_sound2 = pygame.mixer.Sound("sword_sound.wav")
                icicles_sound3 = pygame.mixer.Sound("arrow_sound.wav")
                icicles_sound.set_volume(0.5)
                icicles_sound2.set_volume(0.05)
                icicles_sound3.set_volume(0.5)
                frame_count_skill2=451
                frame_count_skill3=141
            if job == 2:
                Magic_hit_sound = pygame.mixer.Sound("arrow_sound.wav")
                Magic_hit_sound2 = pygame.mixer.Sound("Magic_hit.wav")
                Magic_sound = pygame.mixer.Sound("magic_sound.wav")
                if job2 == 1 and Magic_USE2==0:
                    Magic_sound = pygame.mixer.Sound("sword_sound.wav")
                Magic_sound.set_volume(0.5)
                Magic_hit_sound.set_volume(0.1)
                Magic_hit_sound2.set_volume(0.05)
                frame_count_skill2=431
            if job == 1:
                Sword_sound = pygame.mixer.Sound("sword_sound.wav")
                Sword_sound.set_volume(0.25)
                frame_count_skill2=431
            if job == 0:
                arrow_bounce = pygame.mixer.Sound("arrow_bounce.wav")
                arrow_bounce.set_volume(0.1)
                Arrow_hit_sound = pygame.mixer.Sound("arrow_hit_sound.wav")
                Arrow_hit_sound.set_volume(1)
                Arrow_sound = pygame.mixer.Sound("arrow_sound.wav")
                Arrow_sound.set_volume(0.25)
                frame_count_skill2=405
            P1 = Player(job,0)
            Player_group = pygame.sprite.Group()
            Player_group.add(P1)
            st=1
            Arrow_DOWN=0
            Arrow_ON=0
            Sword_ON=0
            Magic_ON=0
            icicle_ON=0
            Arrow_ON2=0
            Sword_ON2=0
            Magic_ON2=0
            icicle_ON2=0
            Arrow_ON3=0
            Magic_ON3=0
            icicle_ON3=0
            Magic_USE2=0
            attack_count=1
            Sword2=0
            skill2=0
            icicle_skill2=0
            MP=0
            show=1
            count_time_late=0
            loops=1
            while loops:
                screen.fill(Pcolor)
                text_surface = font.render('', True, (255, 255, 255))
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()
                    if event.type == pygame.MOUSEBUTTONUP and event.button == 3:
                        if job == 0:
                            Arrow_DOWN=1
                        if job != 1:
                            skill2=1
                    if event.type == pygame.KEYUP:
                        if event.key == pygame.K_LSHIFT:
                            if job == 0:
                                Arrow_DOWN=1
                            if job != 1:
                                skill2=1
                        if event.key == pygame.K_SPACE:
                            if job == 0:
                                Arrow_sound.play()
                                if sound_onoff==0:
                                    Arrow_sound.stop()
                                if attack_count >= 8:
                                    Arrow_ON=1
                                    if frame_count_skill > 39 or frame_count_skill == -1:
                                        if job2 == 2 and len(Arrows) == 0:
                                            spawn_Arrow()
                                        if job2!=2:
                                            Arrow_sound.play()
                                            if sound_onoff==0:
                                                Arrow_sound.stop()
                                            spawn_Arrow()
                                        frame_count_skill=0
                                if attack_count >= 1 and attack_count < 8:
                                    attack_count=1
                                    Arrow_DOWN=0
                                    P1.attack(int(attack_count))
                            if job == 1:
                                if len(Swords)==0 and Sword2:
                                    Sword2=0
                                    spawn_Sword()
                                    frame_count_skill=0
                                Sword_ON=1
                                if frame_count_skill > 99 or frame_count_skill == -1:
                                    spawn_Sword()
                                    frame_count_skill=0
                                if attack_count >= 1 and attack_count < 6:
                                    attack_count=1
                                    P1.attack(int(attack_count))
                            if job == 2:
                                Magic_ON=1
                                if frame_count_skill > 149 or frame_count_skill == -1:
                                    spawn_Magic()
                                    frame_count_skill=0
                                if attack_count >= 1 and attack_count < 2:
                                    attack_count=24
                                    P1.attack(int(attack_count))
                            if job == 3:
                                icicle_ON=1
                                if frame_count_skill > 199 or frame_count_skill == -1:
                                    spawn_icicle()
                                    frame_count_skill=0
                                if attack_count >= 1 and attack_count < 7:
                                    attack_count=1
                                    P1.attack(int(attack_count))
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_ESCAPE:
                            while 1:
                                loop=0
                                screen.fill(bgcolor)
                                font = pygame.font.Font("Sam3KRFont.ttf", 80)
                                text_surface2 = font.render("일시 정지", True, (255, 255, 255))
                                font = pygame.font.Font("Sam3KRFont.ttf", 60)
                                text_surface = font.render("ESC:종료, space:계속" , True, (255, 255, 255))
                                font = pygame.font.Font("Sam3KRFont.ttf", 40)
                                text_surface3 = font.render("배경 음악 ON/OFF: 왼쪽 방향키, 스킬 사운드 ON/OFF: 오른쪽 방향키" , True, (255, 255, 255))
                                font = pygame.font.Font("Sam3KRFont.ttf", 60)
                                if bg_onoff:
                                    text_surface_onoff = font.render("{ 배경 음악 O }", True, (200, 255, 200))
                                else:
                                    text_surface_onoff = font.render("{ 배경 음악 X }", True, (255, 200, 200))
                                if sound_onoff:
                                    text_surface_onoff2 = font.render("{ 스킬 사운드 O }", True, (200, 255, 200))
                                else:
                                    text_surface_onoff2 = font.render("{ 스킬 사운드 X }", True, (255, 200, 200))
                                besthit = int(open("besthit.txt").read().splitlines()[0])
                                if besthit < count_K-1:
                                    f = open("besthit.txt",'w')
                                    f.write(str(count_K-1))
                                    f.close()
                                    besthit = int(open("besthit.txt").read().splitlines()[0])
                                text_surface_sub = font.render(("LEVEL:"+str(f"{Monster_HP:} ")+" KILL:"+str(f"{count_K-1:4d}")), True, (255, 255, 255))
                                if count_K-1 < 0:
                                    text_surface_sub = font.render(("LEVEL:"+str(f"{Monster_HP:} ")+" KILL:"+str(f"{count_K:4d}")), True, (255, 255, 255))
                                text_surface_sub2 = font.render(("BEST KILL:"+str(f"{besthit:4d}")), True, (255, 255, 255))
                                text_rect0 = text_surface3.get_rect(center=(WIDTH //2, HEIGHT // 2+200))
                                screen.blit(text_surface3, text_rect0)
                                text_rect_onoff = text_surface_onoff.get_rect(center=(WIDTH //2, HEIGHT // 2+300))
                                screen.blit(text_surface_onoff, text_rect_onoff)
                                text_rect_onoff2 = text_surface_onoff2.get_rect(center=(WIDTH //2, HEIGHT // 2+400))
                                screen.blit(text_surface_onoff2, text_rect_onoff2)
                                text_rect3 = text_surface_sub2.get_rect(center=(WIDTH //2, HEIGHT // 2+100))
                                screen.blit(text_surface_sub2, text_rect3)
                                text_rect2 = text_surface_sub.get_rect(center=(WIDTH // 2, 100))
                                screen.blit(text_surface_sub, text_rect2)
                                text_rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2))
                                screen.blit(text_surface, text_rect)
                                text_rect4 = text_surface2.get_rect(center=(WIDTH // 2, HEIGHT // 2-100))
                                screen.blit(text_surface2, text_rect4)
                                hp_group.draw(screen)
                                hp_group.update()
                                for x in range(-7,444,150):
                                    pygame.draw.line(screen, (55, 55, 55),(WIDTH*39/40-x,30),(WIDTH*39/40-x,55),2)
                                pygame.display.flip()
                                for event in pygame.event.get():
                                    if event.type == pygame.KEYDOWN:
                                        if event.key == pygame.K_SPACE:
                                            loop=1
                                            break
                                        if event.key == pygame.K_ESCAPE:
                                            pygame.quit()
                                            sys.exit()
                                        if event.key == pygame.K_LEFT:
                                            bg_onoff = 1-bg_onoff
                                            if bg_onoff==0:
                                                bgmusic.stop()
                                            if bg_onoff:
                                                bgmusic.play(-1)
                                        if event.key == pygame.K_RIGHT:
                                            sound_onoff = 1-sound_onoff
                                if loop:
                                    break
                        if event.key == pygame.K_SPACE:
                            if job == 0:
                                Arrow_DOWN=1
                            if job == 2:
                                P1.attack(int(1))
                        if event.key == pygame.K_LSHIFT:
                            if job == 0:
                                if frame_count_skill2 < 400:
                                    skill2=0
                                    Arrow_ON2=1
                                elif frame_count_skill2 < 403:
                                    Arrow_ON3=1
                                if frame_count_skill2 > 403:
                                    Heal()
                                    frame_count_skill2=0
                                    attack_count=1
                                P1.attack(int(attack_count))
                            if job == 1:
                                if frame_count_skill2 <= 400:
                                    skill2=0
                                    Sword_ON2=1
                                if frame_count_skill2 > 430:
                                    Heal()
                                    if job2 == 3:
                                        Heal()
                                    frame_count_skill2=400
                                    Sword2=1
                                    s_count=0
                                    spawn_Sword()
                                    frame_count_skill2+=1
                                    attack_count=1
                                    P1.attack(int(attack_count))
                            if job == 2:
                                skill2=0
                                if frame_count_skill2 < 420:
                                    Magic_ON2=1
                                elif frame_count_skill2 <= 430:
                                    if skill2:
                                        skill2=0
                                    Magic_ON3=1
                                if frame_count_skill2 > 430:
                                    Heal()
                                    Magic_USE2=1
                                    skill2=1
                                    frame_count_skill2=421
                                    attack_count=1
                                P1.attack(int(attack_count))
                            if job == 3:
                                if frame_count_skill2 < 400:
                                    skill2=0
                                    icicle_ON2=1
                                elif frame_count_skill2 <= 450-46*int(job2==2):
                                    icicle_ON3=0
                                if frame_count_skill2 > 450-46*int(job2==2):
                                    Heal()
                                    Heal()
                                    icicle_ON3=0
                                    if job2 != 1:
                                        spawn_icicle()
                                        icicle_ON=1
                                    if job2 == 1:
                                        icicle_skill2=0
                                    frame_count_skill2=325+76*int(job2!=2)
                                    frame_count_skill3=0
                                    attack_count=1
                                P1.attack(int(attack_count))
                    if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                        if job == 0:
                            Arrow_sound.play()
                            if sound_onoff==0:
                                Arrow_sound.stop()
                            if attack_count >= 8:
                                Arrow_ON=1
                                if frame_count_skill > 39 or frame_count_skill == -1:
                                    spawn_Arrow()
                                    frame_count_skill=0
                            if attack_count >= 1 and attack_count < 8:
                                attack_count=1
                                Arrow_DOWN=0
                                P1.attack(int(attack_count))
                        if job == 1:
                            if len(Swords)==0 and Sword2:
                                Sword2=0
                                spawn_Sword()
                                frame_count_skill=0
                            Sword_ON=1
                            if frame_count_skill > 99 or frame_count_skill == -1:
                                spawn_Sword()
                                frame_count_skill=0
                        if job == 2:
                            Magic_ON=1
                            if frame_count_skill > 149 or frame_count_skill == -1:
                                spawn_Magic()
                                frame_count_skill=0
                        if job == 3:
                            icicle_ON=1
                            if frame_count_skill > 199 or frame_count_skill == -1:
                                spawn_icicle()
                                frame_count_skill=0
                    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                        if job == 0:
                            Arrow_DOWN=1
                    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
                        if job == 0:
                            skill2=0
                            if job == 0:
                                if frame_count_skill2 < 400:
                                    skill2=0
                                    Arrow_ON2=1
                                elif frame_count_skill2 < 403:
                                    Arrow_ON3=1
                                if frame_count_skill2 > 403:
                                    Heal()
                                    frame_count_skill2=0
                                    attack_count=1
                                P1.attack(int(attack_count))
                        if job == 1:
                            if frame_count_skill2 <= 400:
                                skill2=0
                                Sword_ON2=1
                            if frame_count_skill2 > 430:
                                Heal()
                                if job2 == 3:
                                    Heal()
                                frame_count_skill2=400
                                Sword2=1
                                s_count=0
                                spawn_Sword()
                                attack_count=1
                                P1.attack(int(attack_count))
                        if job == 2:
                            if frame_count_skill2 < 420:
                                skill2=0
                                Magic_ON2=1
                            elif frame_count_skill2 <= 430:
                                Magic_ON3=1
                            if frame_count_skill2 > 430:
                                Heal()
                                Magic_USE2=1
                                frame_count_skill2=421
                                attack_count=1
                            P1.attack(int(attack_count))
                        if job == 3:
                            if frame_count_skill2 < 400:
                                skill2=0
                                icicle_ON2=1
                            elif frame_count_skill2 <= 450-46*int(job2==2):
                                icicle_ON3=0
                            if frame_count_skill2 > 450-46*int(job2==2):
                                Heal()
                                Heal()
                                if job2 != 1:
                                    spawn_icicle()
                                    icicle_ON=1
                                if job2 == 1:
                                    icicle_skill2=0
                                frame_count_skill2=325+76*int(job2!=2)
                                frame_count_skill3=0
                                attack_count=1
                            P1.attack(int(attack_count))
                if Magic_USE2:
                    show=0
                    text_surface_sub = font.render(("LEVEL:"+str(f"{Monster_HP:} ")+" KILL:"+str(f"{count_K-1:4d}")), True, (255, 255, 255))
                    if count_K-1 < 0:
                        text_surface_sub = font.render(("LEVEL:"+str(f"{Monster_HP:} ")+" KILL:"+str(f"{count_K:4d}")), True, (255, 255, 255))
                    text_rect2 = text_surface_sub.get_rect(center=(WIDTH // 2, 100))
                    if job2==0:
                        text_surface = font.render(("『폭주』지속 중 남은MP:"+str(+1200-count_Magic_USE2-1)+"MP "), True, (155, 0, 155))
                    if job2==1:
                        text_surface = font.render(("『광폭』지속 중 남은MP:"+str(+1200-count_Magic_USE2-1)+"MP "), True, (0, 0, 155))
                    if job2==2:
                        text_surface = font.render(("『증폭』지속 중 남은MP:"+str(+1200-count_Magic_USE2-1)+"MP "), True, (0, 0, 255))
                    if job2==3:
                        text_surface = font.render(("『폭혈』지속 중 남은MP:"+str(+1200-count_Magic_USE2-1)+"MP "), True, (150, 0, 55))
                    text_rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT - 200))
                    screen.blit(text_surface, text_rect)
                    screen.blit(text_surface_sub, text_rect2)
                    if count_Magic_USE2 == 1200:
                        text_surface = font.render(" ", True, (155, 155, 155))
                        frame_count_skill2=421
                else:
                    show=1
                if show:
                    text_surface_sub = font.render(("LEVEL:"+str(f"{Monster_HP:} ")+" KILL:"+str(f"{count_K-1:4d}")), True, (255, 255, 255))
                    if count_K-1 < 0:
                        text_surface_sub = font.render(("LEVEL:"+str(f"{Monster_HP:} ")+" KILL:"+str(f"{count_K:4d}")), True, (255, 255, 255))
                    text_rect2 = text_surface_sub.get_rect(center=(WIDTH // 2, 100))
                    if job==0:
                        if 404-frame_count_skill2 <= 0:
                            if job2 == 0:
                                text_surface = font.render(("『연사』준비 완료 "), True, (200, 200, 200))
                            if job2 == 1:
                                text_surface = font.render(("『몰살』준비 완료 "), True, (100, 0, 0))
                            if job2 == 2:
                                text_surface = font.render(("『학살』사용중 "), True, (100, 0, 50))
                            if job2 == 3:
                                text_surface = font.render(("『살생』준비 완료 "), True, (150, 250, 150))
                        elif 404-frame_count_skill2 > 5:
                            if job2 == 0:
                                text_surface = font.render(("『연사』사용중 "), True, (200, 200, 200))
                            if job2 == 1:
                                text_surface = font.render(("『몰살』사용중 "), True, (100, 0, 0))
                            if job2 == 2:
                                text_surface = font.render(("『학살』준비 완료 "), True, (100, 0, 50))
                            if job2 == 3:
                                text_surface = font.render(("『살생』사용중 "), True, (150, 250, 150))
                        else:
                            if job2 == 0:
                                text_surface = font.render(("『연사』필요 처치수: "+str(404-frame_count_skill2)+" Kill "), True, (200, 200, 200))
                            if job2 == 1:
                                text_surface = font.render(("『몰살』필요 처치수: "+str(404-frame_count_skill2)+" Kill "), True, (100, 0, 0))
                            if job2 == 2:
                                text_surface = font.render(("『학살』필요 처치수: "+str(404-frame_count_skill2)+" Kill "), True, (100, 0, 50))
                            if job2 == 3:
                                text_surface = font.render(("『살생』필요 처치수: "+str(404-frame_count_skill2)+" Kill "), True, (150, 250, 150))
                    if job==1:
                        if 430-frame_count_skill2<0:
                            if job2 == 0:
                                text_surface = font.render(("『암월』준비 완료 "), True, (0, 0, 100))
                            if job2 == 1:
                                text_surface = font.render(("『월섬』준비 완료 "), True, (200, 0, 0))
                            if job2 == 2:
                                text_surface = font.render(("『일섬』준비 완료 "), True, (200, 50, 100))
                            if job2 == 3:
                                text_surface = font.render(("『멸섬』준비 완료 "), True, (100, 0, 20))
                        else:
                            if job2 == 0:
                                text_surface = font.render(("『암월』필요 처치수: "+str(431-frame_count_skill2)+" Kill "), True, (0, 0, 100))
                            if job2 == 1:
                                text_surface = font.render(("『월섬』필요 처치수: "+str(431-frame_count_skill2)+" Kill "), True, (200, 0, 0))
                            if job2 == 2:
                                text_surface = font.render(("『일섬』필요 처치수: "+str(431-frame_count_skill2)+" Kill "), True, (200, 50, 100))
                            if job2 == 3:
                                text_surface = font.render(("『멸섬』필요 처치수: "+str(431-frame_count_skill2)+" Kill "), True, (100, 0, 20))
                    if job==2:
                        if 430-frame_count_skill2<0:
                            if job2 == 0:
                                text_surface = font.render(("『폭주』준비 완료 "), True, (155, 0, 155))
                            if job2 == 1:
                                text_surface = font.render(("『광폭』준비 완료 "), True, (0, 0, 155))
                            if job2 == 2:
                                text_surface = font.render(("『증폭』준비 완료 "), True, (0, 0, 255))
                            if job2 == 3:
                                text_surface = font.render(("『폭혈』준비 완료 "), True, (150, 0, 55))
                        else:
                            if job2 == 0:
                                text_surface = font.render(("『폭주』필요 처치수: "+str(431-frame_count_skill2)+" Kill "), True, (155, 0, 155))
                            if job2 == 1:
                                text_surface = font.render(("『광폭』필요 처치수: "+str(431-frame_count_skill2)+" Kill "), True, (0, 0, 155))
                            if job2 == 2:
                                text_surface = font.render(("『증폭』필요 처치수: "+str(431-frame_count_skill2)+" Kill "), True, (0, 0, 255))
                            if job2 == 3:
                                text_surface = font.render(("『폭혈』필요 처치수: "+str(431-frame_count_skill2)+" Kill "), True, (150, 0, 55))
                    if job==3:
                        if frame_count_skill2 == 399:
                            frame_count_skill2 = 400
                            for icicle in icicles[2:]:
                                icicles.remove(icicle)
                        if 450-46*int(job2 == 2)-frame_count_skill2<0:
                            if job2 == 0:
                                text_surface = font.render(("『월광』준비 완료 "), True, (200, 200, 255))
                            if job2 == 1:
                                text_surface = font.render(("『진혼』준비 완료 "), True, (120, 0, 25))
                            if job2 == 2:
                                text_surface = font.render(("『혼포』준비 완료 "), True, (20, 100, 20))
                            if job2 == 3:
                                text_surface = font.render(("『초월』준비 완료 "), True, (0, 200, 0))
                        elif 450-frame_count_skill2 > 50:
                            if job2 == 0:
                                text_surface = font.render(("『월광』사용중 "), True, (200, 200, 255))
                            if job2 == 1:
                                text_surface = font.render(("『진혼』사용중 "), True, (120, 0, 25))
                            if job2 == 2:
                                text_surface = font.render(("『혼포』남은 처치수:"+str(400-frame_count_skill2)+" "), True, (20, 100, 20))
                            if job2 == 3:
                                text_surface = font.render(("『초월』사용중 "), True, (0, 200, 0))
                        else:
                            if job2 == 0:
                                text_surface = font.render(("『월광』필요 처치수:"+str(451-frame_count_skill2)+" Kill "), True, (200, 200, 255))
                            if job2 == 1:
                                text_surface = font.render(("『진혼』필요 처치수:"+str(451-frame_count_skill2)+" Kill "), True, (120, 0, 25))
                            if job2 == 2:
                                text_surface = font.render(("『혼포』필요 처치수:"+str(404-frame_count_skill2)+" Kill "), True, (20, 100, 20))
                            if job2 == 3:
                                text_surface = font.render(("『초월』필요 처치수:"+str(451-frame_count_skill2)+" Kill "), True, (0, 200, 0))
                    text_rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT - 200))
                    screen.blit(text_surface, text_rect)
                    screen.blit(text_surface_sub, text_rect2)
                if job == 1:
                    if frame_count_skill2<400:
                        frame_count_skill2+=1
                if job==2:
                    if frame_count_skill2 < 420:
                        Magic_ON2=1
                    if frame_count_skill2 > 420 and frame_count_skill2 <= 430:
                        Magic_ON2=0
                        Magic_ON3=1
                    if frame_count_skill2 > 430:
                        if skill2:
                            Magic_USE2=1
                            skill2=0
                            frame_count_skill2=421
                    if frame_count_skill2 == 430:
                        skill2=0
                if Arrow_DOWN:
                    if attack_count >= 1 and attack_count < 8:
                        attack_count+=0.2
                        pygame.draw.line(screen, (155, 155, 155), (WIDTH-WIDTH/4-WIDTH/16*(attack_count-1.2)+5,HEIGHT-100),(WIDTH/4,HEIGHT-100), _RADIUS*2)
                        pygame.draw.line(screen, (255, 255, 255), (WIDTH-WIDTH/4-WIDTH/16*(attack_count-1.2),HEIGHT-100),(WIDTH/4+5,HEIGHT-100), _RADIUS)
                    P1.attack(int(attack_count))
                if Arrow_ON:
                    attack_count=1
                    frame_count_skill+=1
                    if frame_count_skill == 40:
                        Arrow_ON=0
                        Arrow_DOWN=0
                        attack_count=1
                if Sword_ON and Sword2==0:
                    if frame_count_skill/3 >= 1 and frame_count_skill/3 <= 6:
                        P1.attack(int(frame_count_skill/3))
                        attack_count=frame_count_skill/9*4
                    frame_count_skill+=1
                    pygame.draw.line(screen, (155, 0, 0), (WIDTH/2+WIDTH/4-WIDTH/200*frame_count_skill+5,HEIGHT-100),(WIDTH/2-WIDTH/4,HEIGHT-100), _RADIUS*2)
                    pygame.draw.line(screen, (255, 0, 0), (WIDTH/2+WIDTH/4-WIDTH/200*frame_count_skill,HEIGHT-100),(WIDTH/2-WIDTH/4+5,HEIGHT-100), _RADIUS)
                    if frame_count_skill > 20 and len(Swords)>=2:
                        if job2==job:
                            Swords.remove(Swords[0])
                            Swords.remove(Swords[-1])
                    if frame_count_skill == 100:
                        Sword_ON=0
                        attack_count=1
                    if frame_count_skill == 20:
                        if job2 == 3:
                            Sword_SPEED=12
                            s_count=0
                        if job2 == 0:
                            Sword_SPEED=10*2
                        if job2 == 2:
                            for S in Swords[len(Swords)-322+st:]:
                                Swords.remove(S)
                            st+=1
                            if st == 10:
                                st=1
                        if job2 != 2:
                            for S in Swords[len(Swords)-(len(Swords)+241-53*int(job2==3))*int(job2==3 or job2 == job)-720*int(job2==0)-1:]:
                                Swords.remove(S)
                if Magic_ON:
                    if frame_count_skill/6 >= 1 and frame_count_skill/6 < 3:
                        P1.attack(int(frame_count_skill/6))
                        attack_count=frame_count_skill/9*4
                    frame_count_skill+=1
                    pygame.draw.line(screen, (20, 20, 50), (WIDTH/2+WIDTH/4-WIDTH/300*frame_count_skill+5,HEIGHT-100),(WIDTH/2-WIDTH/4,HEIGHT-100), _RADIUS*2)
                    pygame.draw.line(screen, (100, 100, 150), (WIDTH/2+WIDTH/4-WIDTH/300*frame_count_skill,HEIGHT-100),(WIDTH/2-WIDTH/4+5,HEIGHT-100), _RADIUS)
                    if frame_count_skill == 150:
                        Magic_ON=0
                        attack_count=1
                if icicle_ON:
                    if frame_count_skill == 180 and job2 == 1:
                        for I in icicles[-240:]:
                            icicles.remove(I)
                    if frame_count_skill/3 >= 4 and frame_count_skill/3 <= 14:
                        P1.attack(int(abs(7-frame_count_skill/6)+1))
                        attack_count=(abs(7-frame_count_skill/3)+1)/3*4
                    frame_count_skill+=1
                    if icicle_ON3==0:
                        pygame.draw.line(screen, (0, 55, 0), (WIDTH/2+WIDTH/4-WIDTH/400*frame_count_skill+5,HEIGHT-100),(WIDTH/2-WIDTH/4,HEIGHT-100), _RADIUS*2)
                        pygame.draw.line(screen, (0, 155, 0), (WIDTH/2+WIDTH/4-WIDTH/400*frame_count_skill,HEIGHT-100),(WIDTH/2-WIDTH/4+5,HEIGHT-100), _RADIUS)
                    if frame_count_skill >= 200:
                        icicle_ON=0
                        attack_count=1
                if Arrow_ON2:
                    if skill2:
                        if attack_count >= 8:
                            frame_count_skill2+=1
                        if job2 == 2 and frame_count_skill2 == 400 and len(Arrows) == 0:
                            Arrow_sound.play()
                            if sound_onoff==0:
                                Arrow_sound.stop()
                            spawn_Arrow()
                            Arrow_bounce-=195
                            Arrow_SPEED=90
                        if job2 == 2 and frame_count_skill2 % 10 == 1 and attack_count >= 8 and frame_count_skill2 < 400:
                            P1.attack(1)
                        if job2 != 2 and frame_count_skill2 % 10 == 1 and attack_count >= 8:
                            Arrow_sound.play()
                            if sound_onoff==0:
                                Arrow_sound.stop()
                            spawn_Arrow()
                            P1.attack(1)
                        if job2 == 2 and len(Arrows) == 0:
                            if frame_count_skill2 > 400:
                                Arrow_ON2=0
                                frame_count_skill2=0
                        if job2 != 2:
                            if frame_count_skill2 > 400:
                                Arrow_ON2=0
                                frame_count_skill2-=1
                if Sword_ON2:
                    frame_count_skill2+=1
                    if frame_count_skill2 > 400:
                        Sword_ON2=0
                        frame_count_skill2-=1
                if Magic_ON2:
                    frame_count_skill2+=1
                    if frame_count_skill2 == 421:
                        frame_count_skill2-=1
                        Magic_ON2=0
                if icicle_ON2:
                    frame_count_skill2+=1
                    if frame_count_skill2 > 400:
                        icicle_ON2=0
                        frame_count_skill2-=1
                keys = pygame.key.get_pressed()
                move_player(keys)
                if frame_count % SPAWN_INTERVAL == 0:
                    if Monster_HP >= 6:
                        spawn_Monster(Monster_HP)
                    if job != job2:
                        spawn_Monster(Monster_HP)
                    spawn_Monster(Monster_HP)
                check_collision_AM()
                check_collision_SM()
                check_collision_MM()
                check_collision_iM()
                for Arrow in Arrows:
                    if len(Arrows) > 0 and len(Monsters) > 0 and job2 != 1:
                        arrows.rotate(int(Arrow['pos'][0]), int(Arrow['pos'][1]))
                move_Arrows()
                move_Swords()
                move_Magics()
                move_icicles()
                move_Monsters()
                hp_group.draw(screen)
                hp_group.update()
                for x in range(-7,444,150):
                    pygame.draw.line(screen, (55, 55, 55),(WIDTH*39/40-x,30),(WIDTH*39/40-x,55),2)
                if show!=1 and Magic_USE2!=1:
                    text_surface_sub = font.render(("LEVEL:"+str(f"{Monster_HP:} ")+" KILL:"+str(f"{count_K-1:4d}")), True, (255, 255, 255))
                    if count_K-1 < 0:
                        text_surface_sub = font.render(("LEVEL:"+str(f"{Monster_HP:} ")+" KILL:"+str(f"{count_K:4d}")), True, (255, 255, 255))
                    text_rect2 = text_surface_sub.get_rect(center=(WIDTH // 2, 100))
                    screen.blit(text_surface_sub, text_rect2)
                if check_collision_PM():
                    loops=0
                    screen.fill(Pcolor)
                    font = pygame.font.Font("Sam3KRFont.ttf", 120)
                    bgmusic.stop()
                    Game_over = pygame.mixer.Sound("Game_over.wav")
                    Game_over.set_volume(2)
                    if sound_onoff==0:
                        Game_over.stop()
                    text_surface = font.render("GAME OVER", True, (200, 0, 0))
                    text_rect = text_surface.get_rect(center=(WIDTH / 2, HEIGHT // 2))
                    screen.blit(text_surface, text_rect)
                    font = pygame.font.Font("Sam3KRFont.ttf", 60)
                    besthit = int(open("besthit.txt").read().splitlines()[0])
                    if besthit < count_K-1:
                        f = open("besthit.txt",'w')
                        f.write(str(count_K-1))
                        f.close()
                        besthit = int(open("besthit.txt").read().splitlines()[0])
                    text_surface_sub = font.render(("LEVEL:"+str(f"{Monster_HP:} ")+" KILL:"+str(f"{count_K-1:4d}")), True, (255, 255, 255))
                    if count_K-1 < 0:
                        text_surface_sub = font.render(("LEVEL:"+str(f"{Monster_HP:} ")+" KILL:"+str(f"{count_K:4d}")), True, (255, 255, 255))
                    text_surface_sub2 = font.render(("BEST KILL:"+str(f"{besthit:4d}")), True, (255, 255, 255))
                    text_rect3 = text_surface_sub2.get_rect(center=(WIDTH / 2, 200))
                    screen.blit(text_surface_sub2, text_rect3)
                    text_rect2 = text_surface_sub.get_rect(center=(WIDTH / 2, 100))
                    screen.blit(text_surface_sub, text_rect2)
                    pygame.display.flip()
                    time.sleep(3)
                    P1.move(player_pos,int(attack_count))
                if job2 == 1:
                    arrows.rotate(0,0)
                for Arrow in Arrows:
                    if int(Arrow['pos'][0]) > WIDTH+100+WIDTH*1/2*int(job2==2) or int(Arrow['pos'][0]) < -100-WIDTH/2*int(job2==2) or int(Arrow['pos'][1]) > HEIGHT+100+HEIGHT*1/2*int(job2==2)  or int(Arrow['pos'][1]) < -100-HEIGHT/2*int(job2==2) and Arrows.count(Arrow) > 0:
                        Arrows.remove(Arrow)
                for Sword in Swords:
                    if job2 != 3:
                        if int(Sword['pos'][0]) > WIDTH or int(Sword['pos'][0]) < 0 or int(Sword['pos'][1]) > WIDTH or int(Sword['pos'][1]) < 0:
                            Swords.remove(Sword)
                        if int(Sword['pos'][0]) > WIDTH*2 or int(Sword['pos'][0]) < -WIDTH or int(Sword['pos'][1]) > WIDTH*2 or int(Sword['pos'][1]) < -WIDTH:
                            Swords.remove(Sword)
                for Magic in Magics:
                    if int(Magic['pos'][0]) > WIDTH or int(Magic['pos'][0]) < 0 or int(Magic['pos'][1]) > HEIGHT or int(Magic['pos'][1]) < 0:
                        if job2 != 3:
                            Magics.remove(Magic)
                for icicle in icicles:
                    if job2 != 2:
                        if int(icicle['pos'][0]) > WIDTH or int(icicle['pos'][0]) < 0:
                            icicle['dir'][0]*=-1
                            if job2 == 1:
                                icicle['dir'][1]*=-1
                        if int(icicle['pos'][1]) > HEIGHT or int(icicle['pos'][1]) < 0:
                            icicle['dir'][1]*=-1
                            if job2 == 1:
                                icicle['dir'][0]*=-1
                if job2==job:
                    if len(icicles) > 10:
                        icicles.remove(icicles[0])
                if job2==0:
                    if len(icicles) > 30:
                        icicles.remove(icicles[0])
                Arrow_group = pygame.sprite.Group()
                for Monster in Monsters:
                    if Monster['HP']==14:
                        pygame.draw.circle(screen, (200, 150, 200), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+11)
                        pygame.draw.circle(screen, (175, 100, 175), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+10)
                        pygame.draw.circle(screen, (150, 50, 150), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+9)
                        pygame.draw.circle(screen, (125, 25, 125), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+7)
                        pygame.draw.circle(screen, (100, 25, 100), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+5)
                        pygame.draw.circle(screen, (75, 20, 75), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+3)
                        pygame.draw.circle(screen, (50, 10, 50), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+2)
                        pygame.draw.circle(screen, (25, 5, 25), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+1)
                        pygame.draw.circle(screen, (105, 5, 25), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+1)
                    if Monster['HP']==13:
                        pygame.draw.circle(screen, (0, 0, 0), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+9)
                        pygame.draw.circle(screen, (10, 10, 10), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+8)
                        pygame.draw.circle(screen, (25, 25, 25), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+7)
                        pygame.draw.circle(screen, (50, 50, 50), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+6)
                        pygame.draw.circle(screen, (75, 75, 75), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+5)
                        pygame.draw.circle(screen, (100, 100, 100), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+4)
                        pygame.draw.circle(screen, (120, 120, 120), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+3)
                        pygame.draw.circle(screen, (140, 140, 140), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+1)
                        pygame.draw.circle(screen, (155, 155, 155), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS)
                    if Monster['HP']==12:
                        pygame.draw.circle(screen, (0, 0, 0), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+8)
                        pygame.draw.circle(screen, (25, 25, 25), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+7)
                        pygame.draw.circle(screen, (50, 50, 50), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+6)
                        pygame.draw.circle(screen, (75, 75, 75), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+5)
                        pygame.draw.circle(screen, (100, 100, 100), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+4)
                        pygame.draw.circle(screen, (200, 200, 200), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+3)
                        pygame.draw.circle(screen, (240, 240, 240), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+1)
                        pygame.draw.circle(screen, (255, 255, 255), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS)
                    if Monster['HP']==11:
                        pygame.draw.circle(screen, (50, 0, 50), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+8)
                        pygame.draw.circle(screen, (75, 0, 75), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+7)
                        pygame.draw.circle(screen, (100, 0, 100), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+6)
                        pygame.draw.circle(screen, (200, 0, 200), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+5)
                        pygame.draw.circle(screen, (200, 0, 255), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+4)
                        pygame.draw.circle(screen, (0, 0, 100), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+3)
                        pygame.draw.circle(screen, (100, 0, 255), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+2)
                        pygame.draw.circle(screen, (200, 0, 255), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+1)
                        pygame.draw.circle(screen, (255, 0, 255), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS)
                    if Monster['HP']==10:
                        pygame.draw.circle(screen, (25, 25, 0), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+5)
                        pygame.draw.circle(screen, (50, 50, 0), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+4)
                        pygame.draw.circle(screen, (75, 75, 0), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+3)
                        pygame.draw.circle(screen, (100, 100, 0), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+2)
                        pygame.draw.circle(screen, (255, 255, 200), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+1)
                        pygame.draw.circle(screen, (255, 255, 255), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS)
                    if Monster['HP']==9:
                        pygame.draw.circle(screen, (0, 50, 50), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+5)
                        pygame.draw.circle(screen, (0, 75, 75), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+4)
                        pygame.draw.circle(screen, (0, 90, 100), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+3)
                        pygame.draw.circle(screen, (0, 170, 200), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+2)
                        pygame.draw.circle(screen, (200, 255, 255), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+1)
                        pygame.draw.circle(screen, (255, 255, 255), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS)
                    if Monster['HP']==8:
                        pygame.draw.circle(screen, (0, 50, 0), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+4)
                        pygame.draw.circle(screen, (0, 100, 0), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+3)
                        pygame.draw.circle(screen, (0, 200, 0), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+2)
                        pygame.draw.circle(screen, (200, 255, 255), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+1)
                        pygame.draw.circle(screen, (255, 255, 255), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS)
                    if Monster['HP']==7:
                        pygame.draw.circle(screen, (0, 0, 100), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+4)
                        pygame.draw.circle(screen, (0, 0, 200), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+3)
                        pygame.draw.circle(screen, (0, 0, 255), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+2)
                        pygame.draw.circle(screen, (200, 255, 255), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+1)
                        pygame.draw.circle(screen, (255, 255, 255), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS)
                    if Monster['HP']==6:
                        pygame.draw.circle(screen, (200, 0, 0), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+3)
                        pygame.draw.circle(screen, (255, 200, 0), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+2)
                        pygame.draw.circle(screen, (255, 255, 0), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+1)
                        pygame.draw.circle(screen, (255, 255, 255), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS)
                    if Monster['HP']==5:
                        pygame.draw.circle(screen, (255, 0, 0), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+3)
                        pygame.draw.circle(screen, (255, 255, 0), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+2)
                        pygame.draw.circle(screen, (255, 0, 255), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+1)
                        pygame.draw.circle(screen, (255, 255, 255), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS)
                    if Monster['HP']==4:
                        pygame.draw.circle(screen, (200, 0, 200), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+4)
                        pygame.draw.circle(screen, (0, 200, 200), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+2)
                    if Monster['HP']==3:
                        pygame.draw.circle(screen, (0, 200, 200), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+3)
                        pygame.draw.circle(screen, (200, 200, 0), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+1)
                    if Monster['HP']==2:
                        pygame.draw.circle(screen, (200, 200, 0), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS+2)
                        pygame.draw.circle(screen, (200, 100, 100), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS)
                    if Monster['HP']==1:
                        pygame.draw.circle(screen, (200, 100, 100), (int(Monster['pos'][0]), int(Monster['pos'][1])), Monster_RADIUS)
                for Arrow in Arrows:
                    if job2==2:
                        pygame.draw.aaline(screen,(82, 252, 214),(Arrow['pos'][0],Arrow['pos'][1]),(Arrow['pos'][0]-150*Arrow['dir'][0], Arrow['pos'][1]-150*Arrow['dir'][1]),3)
                    arrows = arrow(Arrow['pos'][0], Arrow['pos'][1],Arrow['Angle'])
                    Arrow_group.add(arrows)
                if Sword2:
                    for _ in range(2):
                        if job2 == 3:
                            if s_count == 0:
                                Sword_SPEED=12
                            if s_count < 400:
                                Sword_SPEED-=0.06
                            if s_count == 400:
                                Sword2=0
                                Sword_SPEED=12
                                s_count=0
                                for S in Swords[len(Swords)-241-(len(Swords)+189)-1:]:
                                    Swords.remove(S)
                            s_count+=1
                for Sword in Swords:
                    if Sword2 == 0:
                        pygame.draw.line(screen, (200+20*int(job2 == 2), 130*int(job2 == 2), 80*int(job2 == 2)), (int(Sword['pos'][0]), int(Sword['pos'][1])),(int(Sword['pos'][0])+int(frame_count_skill/30+Sword['dir'][0])+30*int(job2 == 2)+5*int(job2 == 3), int(Sword['pos'][1])+int(frame_count_skill/30+Sword['dir'][1])+10*int(job2 == 2)), Sword_RADIUS+2*int(job2 == 2))
                    if Sword2 == 1:
                        if job == job2:
                            pygame.draw.line(screen, (180, 180, 255), (int(Sword['pos'][0]), int(Sword['pos'][1])),(int(Sword['pos'][0])+int(1*Sword['dir'][0]+30*int(job2 == 2)+5*int(job2 == 3)), int(Sword['pos'][1])+int(1*Sword['dir'][1])+10*int(job2 == 2)), Sword_RADIUS+2*int(job2 == 2))
                        else:
                            pygame.draw.line(screen, job2_color[job][job2], (int(Sword['pos'][0]), int(Sword['pos'][1])),(int(Sword['pos'][0])+int(1*Sword['dir'][0]+30*int(job2 == 2)+5*int(job2 == 3)), int(Sword['pos'][1])+int(1*Sword['dir'][1])+10*int(job2 == 2)), Sword_RADIUS+2*int(job2 == 2))
                for icicle in icicles:
                    dx2=icicle['dir'][0]
                    dy2=icicle['dir'][1]
                    rx1=dx2 * math.cos(0) - dy2 * math.sin(0)
                    ry1=dx2 * math.sin(0) + dy2 * math.cos(0)
                    dx3=icicle['dir'][0]
                    dy3=icicle['dir'][1]
                    rx2=dx3 * math.cos(0) - dy3 * math.sin(0) - 30*dx2
                    ry2=dx3 * math.sin(0) + dy3 * math.cos(0) + 30*dy2
                    dx4=icicle['dir'][0]
                    dy4=icicle['dir'][1]
                    rx3=dx4 * math.cos(0) - dy4 * math.sin(0) + 30*dx2
                    ry3=dx4 * math.sin(0) + dy4 * math.cos(0) - 30*dy2
                    dx5=icicle['dir'][0]
                    dy5=icicle['dir'][1]
                    rx4=dx5 * math.cos(0) - dy5 * math.sin(0) + 60*dx2
                    ry4=dx5 * math.sin(0) + dy5 * math.cos(0) - 60*dy2
                    dx6=icicle['dir'][0]
                    dy6=icicle['dir'][1]
                    rx5=dx6 * math.cos(0) - dy6 * math.sin(0) - 60*dx2
                    ry5=dx6 * math.sin(0) + dy6 * math.cos(0) + 60*dy2
                    if job2 == 2:
                        if frame_count_skill3 < 241:
                            if frame_count_skill3 % 4 == 0:
                                spawn_icicle()
                            frame_count_skill3+=1
                        pygame.draw.circle(screen, icicle['color'], (int(icicle['pos'][0]), int(icicle['pos'][1])), icicle['size'])
                    if job2 == 1:
                        pygame.draw.line(screen, (80, 180, 180), (int(icicle['pos'][0]), int(icicle['pos'][1])),(int(icicle['pos'][0])+40*rx1, int(icicle['pos'][1])+40*ry1),icicle_RADIUS)
                    if job2 == 0:
                        if icicle_ON3==1:
                            icicle_ON3=0
                            pygame.draw.line(screen, (200, 200, 255), (int(icicle['pos'][0]),int(icicle['pos'][1])),(int(icicle['pos'][0])+30*rx1,int(icicle['pos'][1])+30*ry1),icicle_RADIUS)
                            pygame.draw.line(screen, (200, 200, 255), (int(icicle['pos'][0]),int(icicle['pos'][1])),(int(icicle['pos'][0])+30*rx2,int(icicle['pos'][1])+30*ry2),icicle_RADIUS)
                            pygame.draw.line(screen, (200, 200, 255), (int(icicle['pos'][0]),int(icicle['pos'][1])),(int(icicle['pos'][0])+30*rx3,int(icicle['pos'][1])+30*ry3),icicle_RADIUS)
                            pygame.draw.line(screen, (200, 200, 255), (int(icicle['pos'][0]),int(icicle['pos'][1])),(int(icicle['pos'][0])+30*rx4,int(icicle['pos'][1])+30*ry4),icicle_RADIUS)
                            pygame.draw.line(screen, (200, 200, 255), (int(icicle['pos'][0]),int(icicle['pos'][1])),(int(icicle['pos'][0])+30*rx5,int(icicle['pos'][1])+30*ry5),icicle_RADIUS)
                        else:
                            pygame.draw.line(screen, (200, 200, 255), (int(icicle['pos'][0]),int(icicle['pos'][1])),(int(icicle['pos'][0])+30*rx1,int(icicle['pos'][1])+30*ry1),icicle_RADIUS)
                    if job2 == job:
                        pygame.draw.line(screen, (200, 255, 0), (int(icicle['pos'][0]),int(icicle['pos'][1])),(int(icicle['pos'][0])+30*rx1,int(icicle['pos'][1])+30*ry1),1)
                for Magic in Magics:
                    if job2 == 0:
                        if r//100 == 0:
                            if Magic_USE2:
                                pygame.draw.circle(screen, (0, 0, 100), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS*7)
                                pygame.draw.circle(screen, (0, 0, 120), (int(Magic['pos'][0]), int(Magic['pos'][1])), (Magic_RADIUS-2)*7)
                                pygame.draw.circle(screen, (0, 0, 140), (int(Magic['pos'][0]), int(Magic['pos'][1])), (Magic_RADIUS-4)*7)
                                pygame.draw.circle(screen, (0, 0, 170), (int(Magic['pos'][0]), int(Magic['pos'][1])), (Magic_RADIUS-6)*7)
                                pygame.draw.circle(screen, (0, 0, 190), (int(Magic['pos'][0]), int(Magic['pos'][1])), (Magic_RADIUS-8)*7)
                                pygame.draw.circle(screen, (0, 0, 220), (int(Magic['pos'][0]), int(Magic['pos'][1])), (Magic_RADIUS-10)*7)
                            else:
                                pygame.draw.circle(screen, (0, 0, 100), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS)
                                pygame.draw.circle(screen, (0, 0, 120), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS-2)
                                pygame.draw.circle(screen, (0, 0, 140), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS-4)
                                pygame.draw.circle(screen, (0, 0, 170), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS-6)
                                pygame.draw.circle(screen, (0, 0, 190), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS-8)
                                pygame.draw.circle(screen, (0, 0, 220), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS-10)
                        if r//100 == 1:
                            if Magic_USE2:
                                pygame.draw.circle(screen, (160,0,0), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS*7)
                                pygame.draw.circle(screen, (177,0,0), (int(Magic['pos'][0]), int(Magic['pos'][1])), (Magic_RADIUS-2)*7)
                                pygame.draw.circle(screen, (190,0,0), (int(Magic['pos'][0]), int(Magic['pos'][1])), (Magic_RADIUS-4)*7)
                                pygame.draw.circle(screen, (200,0,0), (int(Magic['pos'][0]), int(Magic['pos'][1])), (Magic_RADIUS-6)*7)
                                pygame.draw.circle(screen, (210,0,0), (int(Magic['pos'][0]), int(Magic['pos'][1])), (Magic_RADIUS-8)*7)
                                pygame.draw.circle(screen, (220,0,0), (int(Magic['pos'][0]), int(Magic['pos'][1])), (Magic_RADIUS-10)*7)
                            else:
                                pygame.draw.circle(screen, (160,0,0), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS)
                                pygame.draw.circle(screen, (177,0,0), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS-2)
                                pygame.draw.circle(screen, (190,0,0), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS-4)
                                pygame.draw.circle(screen, (200,0,0), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS-6)
                                pygame.draw.circle(screen, (210,0,0), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS-8)
                                pygame.draw.circle(screen, (220,0,0), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS-10)
                        if r//100 == 2:
                            if Magic_USE2:
                                Angles = frame_count/6
                                pygame.draw.circle(screen, (100, 0, 100), (int(Magic['pos'][0]+Magic_RADIUS*15*math.cos(Angles)), int(Magic['pos'][1]+Magic_RADIUS*15*math.sin(Angles))), Magic_RADIUS*5*2)
                                pygame.draw.circle(screen, (80, 0, 80), (int(Magic['pos'][0]+Magic_RADIUS*15*math.cos(Angles-1/3)), int(Magic['pos'][1]+Magic_RADIUS*15*math.sin(Angles-1/3))), Magic_RADIUS*5*2)
                                pygame.draw.circle(screen, Pcolor, (int(Magic['pos'][0]+Magic_RADIUS*15*math.cos(Angles-2/3)), int(Magic['pos'][1]+Magic_RADIUS*15*math.sin(Angles-2/3))), Magic_RADIUS*5*2)
                                pygame.draw.circle(screen, (100, 0, 100), (int(Magic['pos'][0]+Magic_RADIUS*15*math.cos(Angles-2)), int(Magic['pos'][1]+Magic_RADIUS*15*math.sin(Angles-2))), Magic_RADIUS*5*2)
                                pygame.draw.circle(screen, (80, 0, 80), (int(Magic['pos'][0]+Magic_RADIUS*15*math.cos(Angles-1/3-2)), int(Magic['pos'][1]+Magic_RADIUS*15*math.sin(Angles-1/3-2))), Magic_RADIUS*5*2)
                                pygame.draw.circle(screen, Pcolor, (int(Magic['pos'][0]+Magic_RADIUS*15*math.cos(Angles-2/3-2)), int(Magic['pos'][1]+Magic_RADIUS*15*math.sin(Angles-2/3-2))), Magic_RADIUS*5*2)
                                pygame.draw.circle(screen, (100, 0, 100), (int(Magic['pos'][0]+Magic_RADIUS*15*math.cos(Angles-4)), int(Magic['pos'][1]+Magic_RADIUS*15*math.sin(Angles-4))), Magic_RADIUS*5*2)
                                pygame.draw.circle(screen, (80, 0, 80), (int(Magic['pos'][0]+Magic_RADIUS*15*math.cos(Angles-1/3-4)), int(Magic['pos'][1]+Magic_RADIUS*15*math.sin(Angles-1/3-4))), Magic_RADIUS*5*2)
                                pygame.draw.circle(screen, Pcolor, (int(Magic['pos'][0]+Magic_RADIUS*15*math.cos(Angles-2/3-4)), int(Magic['pos'][1]+Magic_RADIUS*15*math.sin(Angles-2/3-4))), Magic_RADIUS*5*2)
                                pygame.draw.circle(screen, (160,0,160), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS*8)
                                pygame.draw.circle(screen, (177,0,177), (int(Magic['pos'][0]), int(Magic['pos'][1])), (Magic_RADIUS-0.75)*8)
                                pygame.draw.circle(screen, (190,0,190), (int(Magic['pos'][0]), int(Magic['pos'][1])), (Magic_RADIUS-1.5)*8)
                                pygame.draw.circle(screen, (200,0,200), (int(Magic['pos'][0]), int(Magic['pos'][1])), (Magic_RADIUS-2.25)*8)
                                pygame.draw.circle(screen, (210,0,210), (int(Magic['pos'][0]), int(Magic['pos'][1])), (Magic_RADIUS-3)*8)
                                pygame.draw.circle(screen, (220,0,220), (int(Magic['pos'][0]), int(Magic['pos'][1])), (Magic_RADIUS-3.75)*8)
                            else:
                                pygame.draw.circle(screen, (160,0,160), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS*8)
                                pygame.draw.circle(screen, (177,0,177), (int(Magic['pos'][0]), int(Magic['pos'][1])), (Magic_RADIUS-0.75)*8)
                                pygame.draw.circle(screen, (190,0,190), (int(Magic['pos'][0]), int(Magic['pos'][1])), (Magic_RADIUS-1.5)*8)
                                pygame.draw.circle(screen, (200,0,200), (int(Magic['pos'][0]), int(Magic['pos'][1])), (Magic_RADIUS-2.25)*8)
                                pygame.draw.circle(screen, (210,0,210), (int(Magic['pos'][0]), int(Magic['pos'][1])), (Magic_RADIUS-3)*8)
                                pygame.draw.circle(screen, (220,0,220), (int(Magic['pos'][0]), int(Magic['pos'][1])), (Magic_RADIUS-3.75)*8)
                    if job2 == 1:
                        if pygame.mouse.get_pos()[0] < player_pos[0]:
                            Angles = frame_count/5*3
                        if pygame.mouse.get_pos()[0] > player_pos[0]:
                            Angles = -frame_count/5*3
                        if Magic_USE2:
                            pygame.draw.circle(screen, (100, 0, 100), (int(Magic['pos'][0]+1/2*Magic_RADIUS*3*math.cos(Angles)), int(Magic['pos'][1]+1/2*Magic_RADIUS*3*math.sin(Angles))), Magic_RADIUS)
                            pygame.draw.circle(screen, (80, 0, 80), (int(Magic['pos'][0]+1/2*Magic_RADIUS*3*math.cos(Angles-1/3)), int(Magic['pos'][1]+1/2*Magic_RADIUS*3*math.sin(Angles-1/3))), Magic_RADIUS)
                            pygame.draw.circle(screen, Pcolor, (int(Magic['pos'][0]+1/2*Magic_RADIUS*3*math.cos(Angles-2/3)), int(Magic['pos'][1]+1/2*Magic_RADIUS*3*math.sin(Angles-2/3))), Magic_RADIUS)
                            pygame.draw.circle(screen, (100, 0, 100), (int(Magic['pos'][0]+1/2*Magic_RADIUS*3*math.cos(Angles-2)), int(Magic['pos'][1]+1/2*Magic_RADIUS*3*math.sin(Angles-2))), Magic_RADIUS)
                            pygame.draw.circle(screen, (80, 0, 80), (int(Magic['pos'][0]+1/2*Magic_RADIUS*3*math.cos(Angles-1/3-2)), int(Magic['pos'][1]+1/2*Magic_RADIUS*3*math.sin(Angles-1/3-2))), Magic_RADIUS)
                            pygame.draw.circle(screen, Pcolor, (int(Magic['pos'][0]+1/2*Magic_RADIUS*3*math.cos(Angles-2/3-2)), int(Magic['pos'][1]+1/2*Magic_RADIUS*3*math.sin(Angles-2/3-2))), Magic_RADIUS)
                            pygame.draw.circle(screen, (100, 0, 100), (int(Magic['pos'][0]+1/2*Magic_RADIUS*3*math.cos(Angles-4)), int(Magic['pos'][1]+1/2*Magic_RADIUS*3*math.sin(Angles-4))), Magic_RADIUS)
                            pygame.draw.circle(screen, (80, 0, 80), (int(Magic['pos'][0]+1/2*Magic_RADIUS*3*math.cos(Angles-1/3-4)), int(Magic['pos'][1]+1/2*Magic_RADIUS*3*math.sin(Angles-1/3-4))), Magic_RADIUS)
                            pygame.draw.circle(screen, Pcolor, (int(Magic['pos'][0]+1/2*Magic_RADIUS*3*math.cos(Angles-2/3-4)), int(Magic['pos'][1]+1/2*Magic_RADIUS*3*math.sin(Angles-2/3-4))), Magic_RADIUS)
                        else:
                            pygame.draw.circle(screen, (100, 0, 0), (int(Magic['pos'][0]+1/2*Magic_RADIUS*3*math.cos(Angles)), int(Magic['pos'][1]+1/2*Magic_RADIUS*3*math.sin(Angles))), Magic_RADIUS)
                            pygame.draw.circle(screen, (80, 0, 0), (int(Magic['pos'][0]+1/2*Magic_RADIUS*3*math.cos(Angles-1/3)), int(Magic['pos'][1]+1/2*Magic_RADIUS*3*math.sin(Angles-1/3))), Magic_RADIUS)
                            pygame.draw.circle(screen, Pcolor, (int(Magic['pos'][0]+1/2*Magic_RADIUS*3*math.cos(Angles-2/3)), int(Magic['pos'][1]+1/2*Magic_RADIUS*3*math.sin(Angles-2/3))), Magic_RADIUS)
                            pygame.draw.circle(screen, (100, 0, 0), (int(Magic['pos'][0]+1/2*Magic_RADIUS*3*math.cos(Angles-2)), int(Magic['pos'][1]+1/2*Magic_RADIUS*3*math.sin(Angles-2))), Magic_RADIUS)
                            pygame.draw.circle(screen, (80, 0, 0), (int(Magic['pos'][0]+1/2*Magic_RADIUS*3*math.cos(Angles-1/3-2)), int(Magic['pos'][1]+1/2*Magic_RADIUS*3*math.sin(Angles-1/3-2))), Magic_RADIUS)
                            pygame.draw.circle(screen, Pcolor, (int(Magic['pos'][0]+1/2*Magic_RADIUS*3*math.cos(Angles-2/3-2)), int(Magic['pos'][1]+1/2*Magic_RADIUS*3*math.sin(Angles-2/3-2))), Magic_RADIUS)
                            pygame.draw.circle(screen, (100, 0, 0), (int(Magic['pos'][0]+1/2*Magic_RADIUS*3*math.cos(Angles-4)), int(Magic['pos'][1]+1/2*Magic_RADIUS*3*math.sin(Angles-4))), Magic_RADIUS)
                            pygame.draw.circle(screen, (80, 0, 0), (int(Magic['pos'][0]+1/2*Magic_RADIUS*3*math.cos(Angles-1/3-4)), int(Magic['pos'][1]+1/2*Magic_RADIUS*3*math.sin(Angles-1/3-4))), Magic_RADIUS)
                            pygame.draw.circle(screen, Pcolor, (int(Magic['pos'][0]+1/2*Magic_RADIUS*3*math.cos(Angles-2/3-4)), int(Magic['pos'][1]+1/2*Magic_RADIUS*3*math.sin(Angles-2/3-4))), Magic_RADIUS)
                    if job2 == 3:
                        if 1:
                            d_x=20
                            hp3=heart(d_x)
                            d_x=50
                            hp2=heart(d_x)
                            d_x=80
                            hp1=heart(d_x)
                            d_x=110
                            hp4=heart(d_x)
                            d_x=140
                            hp5=heart(d_x)
                            d_x=170
                            hp6=heart(d_x)
                            d_x=200
                            hp7=heart(d_x)
                            d_x=230
                            hp8=heart(d_x)
                            d_x=260
                            hp9=heart(d_x)
                            d_x=290
                            hp10=heart(d_x)
                            d_x=320
                            hp11=heart(d_x)
                            d_x=350
                            hp12=heart(d_x)
                            d_x=380
                            hp13=heart(d_x)
                            d_x=410
                            hp14=heart(d_x)
                            d_x=440
                            hp15=heart(d_x)
                            H_list=[hp3,hp2,hp1,hp4,hp5,hp6,hp7,hp8,hp9,hp10,hp11,hp12,hp13,hp14,hp15]
                            if count_h > -9:
                                for H in H_list[1-count_h:]:
                                    H_list.remove(H)
                            hp_group = pygame.sprite.Group()
                            for H in H_list:
                                hp_group.add(H)
                        if Magic_USE2:
                            pygame.draw.circle(screen, (160,0,0), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS*14)
                            pygame.draw.circle(screen, (170,0,0), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS*14-14)
                            pygame.draw.circle(screen, (180,0,0), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS*14-28)
                            pygame.draw.circle(screen, (190,0,0), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS*14-42)
                            pygame.draw.circle(screen, (200,0,0), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS*14-56)
                            pygame.draw.circle(screen, (210,0,0), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS*14-70)
                            pygame.draw.circle(screen, (220,0,0), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS*14-84)
                        else:
                            pygame.draw.circle(screen, (160,0,0), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS)
                            pygame.draw.circle(screen, (170,0,0), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS-1)
                            pygame.draw.circle(screen, (180,0,0), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS-2)
                            pygame.draw.circle(screen, (190,0,0), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS-3)
                            pygame.draw.circle(screen, (200,0,0), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS-4)
                            pygame.draw.circle(screen, (210,0,0), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS-5)
                            pygame.draw.circle(screen, (220,0,0), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS-6)
                        for Magic in Magics:
                            if frame_count_skill > 10 and Magic['dir'][1]/Magic['dir'][0] != abs(player_pos[1] - Magic['pos'][1])/(abs(player_pos[0] - Magic['pos'][0])+int(player_pos[0] == Magic['pos'][0])) and abs(int(Magic['pos'][0]-player_pos[0])) <= 70 and abs(int(Magic['pos'][1]-player_pos[1])) <= 70:
                                Magics.remove(Magic)
                    if job2 == job:
                        if Magic_USE2:
                            pygame.draw.circle(screen, (0, 90, 220), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS*7)
                        else:
                            pygame.draw.circle(screen, (0, 90, 220), (int(Magic['pos'][0]), int(Magic['pos'][1])), Magic_RADIUS)
                if job == 0:
                    if job2!=1:
                        Arrow_group.draw(screen)
                        Arrow_group.update()
                    if job2==1:
                        for Arrow in Arrows:
                            pygame.draw.line(screen, (255, 150, 120), (int(Arrow['pos'][0]),int(Arrow['pos'][1])),(int(Arrow['pos'][0])+30*Arrow['dir'][0],int(Arrow['pos'][1])+30*Arrow['dir'][1]),Arrow_RADIUS)
                Player_group.draw(screen)
                Player_group.update()
                P1.move(player_pos,int(attack_count))
                screen.blit(text_surface, text_rect)
                pygame.display.flip()
                if count_K == 350:
                    bgmusic.stop()
                    bgmusic = pygame.mixer.Sound("2job_sound.wav")
                    bgmusic.set_volume(0.5)
                    bgmusic.play(-1)
                    if bg_onoff==0:
                        bgmusic.stop()
                if count_K >= 350 and once_run:
                    frame_count=0
                    for Monster in Monsters:
                        Monsters.remove(Monster)
                    second_job=1
                if count_K < 350:
                    second_job=0
                if count_K > 350 and second_job:
                    if job2 != job:
                        once_run=0
                        second_job=0
                while second_job:
                    count_h=-4-2*int(job==3)
                    d_x=20
                    hp3=heart(d_x)
                    d_x=50
                    hp2=heart(d_x)
                    d_x=80
                    hp1=heart(d_x)
                    d_x=110
                    hp4=heart(d_x)
                    d_x=140
                    hp5=heart(d_x)
                    d_x=170
                    hp6=heart(d_x)
                    d_x=200
                    hp7=heart(d_x)
                    d_x=230
                    hp8=heart(d_x)
                    d_x=260
                    hp9=heart(d_x)
                    d_x=290
                    hp10=heart(d_x)
                    d_x=320
                    hp11=heart(d_x)
                    d_x=350
                    hp12=heart(d_x)
                    d_x=380
                    hp13=heart(d_x)
                    d_x=410
                    hp14=heart(d_x)
                    d_x=440
                    hp15=heart(d_x)
                    H_list=[hp3,hp2,hp1,hp4,hp5,hp6,hp7,hp8,hp9,hp10,hp11,hp12,hp13,hp14,hp15]
                    for H in H_list[1-count_h:]:
                        H_list.remove(H)
                    hp_group = pygame.sprite.Group()
                    for H in H_list:
                        hp_group.add(H)
                    choose_group = pygame.sprite.Group()
                    clock.tick(120)
                    screen.fill((0, 0, 0))
                    for event in pygame.event.get():
                        if event.type == pygame.QUIT:
                            pygame.quit()
                            sys.exit()
                        if event.type == pygame.KEYDOWN:
                            skip2=1
                            if event.key == pygame.K_SPACE:
                                font = pygame.font.Font("Sam3KRFont.ttf", 50)
                            if event.key == pygame.K_LEFT:
                                if job2 == 0:
                                    job2+=1
                                job2-=1
                            if event.key == pygame.K_RIGHT:
                                if job2 == 3:
                                    job2-=1
                                job2+=1
                        if event.type == pygame.KEYUP:
                            if event.key == pygame.K_SPACE:
                                font = pygame.font.Font("Sam3KRFont.ttf", 60)
                                if job != job2:
                                    count_K+=1
                                    Pcolor = Pcolors[job]
                                    font = pygame.font.Font("Sam3KRFont.ttf", 50)
                                    text_surface2 = font.render("시스템:"+second_jobs[job][job2]+"를 선택하셨습니다.", True, (180,195,200))
                                    font = pygame.font.Font("Sam3KRFont.ttf", 60)
                                    text_surface = font.render("???:"+"강해져라..", True, (100,0,0))
                                    bgmusic.stop()
                                    bgmusic = pygame.mixer.Sound("fastbgmusic2.wav")
                                    bgmusic.set_volume(0.25)
                                    bgmusic.play(-1)
                                    if bg_onoff==0:
                                        bgmusic.stop()
                                    text_rect2 = text_surface2.get_rect(center=(WIDTH // 2, HEIGHT // 2+300))
                                    text_rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2+200))
                                    screen.blit(text_surface2, text_rect2)
                                    screen.blit(text_surface, text_rect)
                                    pygame.display.flip()
                                    time.sleep(1)
                                    second_job=0
                            if event.key == pygame.K_ESCAPE:
                                pygame.quit()
                                sys.exit()
                    frame_count+=2
                    if frame_count/180 < 1:
                        text_surfaceL = font.render('', True, (0,0,0))
                        text_surfaceR = font.render('', True, (0,0,0))
                        text_surface = font.render("???:"+"..", True, (255-abs(180-frame_count)//2, 0, 0))
                    elif frame_count/180 < 2:
                        text_surface = font.render("???:"+"...", True, (255-abs(540-frame_count)//2,0,0))
                    elif frame_count/180 < 2.7:
                        text_surface = font.render("???:"+"힘을 선택해라", True, (abs(-720+frame_count)//2, 0, 0))
                    if frame_count/180 > 2.7 or skip2:
                        player_pos=[WIDTH//2,HEIGHT//2]
                        if job2 == 0:
                            choose = Player(job2,1)
                            choose_group.add(choose)
                            text_surfaceL = font.render(('[<'+' '*int(len(list(second_jobs[job][job2]))!=2)+' '*len(list(second_jobs[job][job2]))), True, job2_color[job][job2])
                            text_surfaceR = font.render((' '*len(list(second_jobs[job][job2]))+' '*int(len(list(second_jobs[job][job2]))!=2)+'>]'), True, job2_color[job][job2])
                            text_surface = font.render(second_jobs[job][job2], True, job2_color[job][job2])
                        if job2 == 1:
                            choose = Player(job2,1)
                            choose_group.add(choose)
                            text_surfaceL = font.render(('[<'+' '*int(len(list(second_jobs[job][job2]))!=2)+' '*len(list(second_jobs[job][job2]))), True, job2_color[job][job2])
                            text_surfaceR = font.render((' '*len(list(second_jobs[job][job2]))+' '*int(len(list(second_jobs[job][job2]))!=2)+'>]'), True, job2_color[job][job2])
                            text_surface = font.render(second_jobs[job][job2], True, job2_color[job][job2])
                        if job2 == 2:
                            choose = Player(job2,1)
                            choose_group.add(choose)
                            text_surfaceL = font.render(('[<'+' '*int(len(list(second_jobs[job][job2]))!=2)+' '*len(list(second_jobs[job][job2]))), True, job2_color[job][job2])
                            text_surfaceR = font.render((' '*len(list(second_jobs[job][job2]))+' '*int(len(list(second_jobs[job][job2]))!=2)+'>]'), True, job2_color[job][job2])
                            text_surface = font.render(second_jobs[job][job2], True, job2_color[job][job2])
                        if job2 == 3:
                            choose = Player(job2,1)
                            choose_group.add(choose)
                            text_surfaceL = font.render(('[<'+' '*int(len(list(second_jobs[job][job2]))!=2)+' '*len(list(second_jobs[job][job2]))), True, job2_color[job][job2])
                            text_surfaceR = font.render((' '*len(list(second_jobs[job][job2]))+' '*int(len(list(second_jobs[job][job2]))!=2)+'>]'), True, job2_color[job][job2])
                            text_surface = font.render(second_jobs[job][job2], True, job2_color[job][job2])
                        if job == job2:
                            text_surfaceL = font.render('<   ', True, (40, 40, 40))
                            text_surfaceR = font.render('   >', True, (40, 40, 40))
                            text_surface = font.render('선택중', True, (40, 40, 40))
                    text_rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2+300))
                    text_rectL = text_surfaceL.get_rect(center=(WIDTH // 2-80, HEIGHT // 2+300))
                    text_rectR = text_surfaceR.get_rect(center=(WIDTH // 2+80, HEIGHT // 2+300))
                    screen.blit(text_surface, text_rect)
                    screen.blit(text_surfaceL, text_rectL)
                    screen.blit(text_surfaceR, text_rectR)
                    choose_group.draw(screen)
                    choose_group.update()
                    if frame_count % 3 == 0:
                        pygame.display.flip()
                    if job == 0 and job2 == 1:
                        Arrow_RADIUS=6*WIDTH//1920
                        Arrow_SPEED=80
                        defense=4
                        damage=6
                    if job == 0 and job2 == 2:
                        Arrow_RADIUS=3*WIDTH//1920
                        Arrow_SPEED=60
                        defense=4
                        damage=4
                    if job == 0 and job2 == 3:
                        Arrow_RADIUS=4*WIDTH//1920
                        Arrow_SPEED=45
                        defense=4
                        damage=4
                    if job == 1 and job2 == 0:
                        Sword_SPEED=10*2
                        Sword_RADIUS=15*WIDTH//1920
                        defense=4
                        damage=6
                    if job == 1 and job2 == 2:
                        Sword_SPEED=24
                        Sword_RADIUS=10*WIDTH//1920
                        defense=4
                        damage=6
                    if job == 1 and job2 == 3:
                        Sword_SPEED=12
                        Sword_RADIUS=3*WIDTH//1920
                        defense=4
                        damage=2
                    if job == 2 and job2 == 0:
                        Magic_SPEED=6*2
                        Magic_RADIUS=20*WIDTH//1920
                        defense=4
                        damage=4
                    if job == 2 and job2 == 1:
                        Magic_SPEED=20*2
                        Magic_RADIUS=15*WIDTH//1920
                        defense=4
                        damage=6
                    if job == 2 and job2 == 3:
                        Magic_SPEED=20*2
                        Magic_RADIUS=15*WIDTH//1920
                        damage=5
                        defense=4
                    if job == 3 and job2 == 0:
                        icicle_SPEED=46*2
                        icicle_RADIUS = 3*WIDTH//1920
                        defense=4
                        damage=6
                    if job == 3 and job2 == 1:
                        icicle_RADIUS=3*WIDTH//1920
                        icicle_SPEED=22
                        defense=4
                        damage=2
                    if job == 3 and job2 == 2:
                        icicle_RADIUS=random.randint(7,20)*WIDTH//1920
                        icicle_SPEED=random.randint(7,15)*2
                        damage=6
                        defense=4
                    if second_job==0:
                        break
                if count_h < -14+7*int(job2 == job):
                    count_h = -14+7*int(job2 == job)
                d_x=20
                hp3=heart(d_x)
                d_x=50
                hp2=heart(d_x)
                d_x=80
                hp1=heart(d_x)
                d_x=110
                hp4=heart(d_x)
                d_x=140
                hp5=heart(d_x)
                d_x=170
                hp6=heart(d_x)
                d_x=200
                hp7=heart(d_x)
                d_x=230
                hp8=heart(d_x)
                d_x=260
                hp9=heart(d_x)
                d_x=290
                hp10=heart(d_x)
                d_x=320
                hp11=heart(d_x)
                d_x=350
                hp12=heart(d_x)
                d_x=380
                hp13=heart(d_x)
                d_x=410
                hp14=heart(d_x)
                d_x=440
                hp15=heart(d_x)
                H_list=[hp3,hp2,hp1,hp4,hp5,hp6,hp7,hp8,hp9,hp10,hp11,hp12,hp13,hp14,hp15]
                for H in H_list[1-count_h:]:
                    H_list.remove(H)
                hp_group = pygame.sprite.Group()
                for H in H_list:
                    hp_group.add(H)
                if -50 <= frame_count_heart and frame_count_heart <= 50 and heat:
                    Pcolor = (100+100-abs(frame_count_heart)*2,100+10-abs(frame_count_heart)/5,110)
                if frame_count_heart >= 51:
                    Pcolor=Pcolors[job]
                    frame_count_heart2=-51
                    frame_count_heart=-51
                    heat=0
                if frame_count_heart < 51 and heat:
                    frame_count_heart+=1
                if frame_count_heart2 >= 51 and heal:
                    Pcolor=bgcolor
                    frame_count_heart2=-51
                    frame_count_heart=-51
                    heal=0
                if frame_count_heart2 < 51 and heal:
                    Pcolor = (100+10-abs(frame_count_heart2)/5,100+100-abs(frame_count_heart2)*2,110)
                    frame_count_heart2+=1
                if frame_count%2400 == 0 and frame_count != 0:
                    SPAWN_INTERVAL/=8
                if SPAWN_INTERVAL < 0.25-0.24*(int(360 < SPAWN_INTERVAL)):
                    SPAWN_INTERVAL=360
                    Monster_HP+=1
                    if Monster_HP==15:
                        loops=0
                        screen.fill(Pcolor)
                        font = pygame.font.Font("Sam3KRFont.ttf", 120)
                        bgmusic.stop()
                        text_surface = font.render("Game Clear", True, (0, 255, 25))
                        text_rect = text_surface.get_rect(center=(WIDTH / 2, HEIGHT // 2))
                        screen.blit(text_surface, text_rect)
                        font = pygame.font.Font("Sam3KRFont.ttf", 60)
                        besthit = int(open("besthit.txt").read().splitlines()[0])
                        if besthit < count_K-1:
                            f = open("besthit.txt",'w')
                            f.write(str(count_K-1))
                            f.close()
                            besthit = int(open("besthit.txt").read().splitlines()[0])
                        text_surface_sub = font.render(("LEVEL:"+str(f"{Monster_HP:} ")+" KILL:"+str(f"{count_K-1:4d}")), True, (255, 255, 255))
                        if count_K-1 < 0:
                            text_surface_sub = font.render(("LEVEL:"+str(f"{Monster_HP:} ")+" KILL:"+str(f"{count_K:4d}")), True, (255, 255, 255))
                        text_surface_sub2 = font.render(("BEST KILL:"+str(f"{besthit:4d}")), True, (255, 255, 255))
                        text_rect3 = text_surface_sub2.get_rect(center=(WIDTH / 2, 200))
                        screen.blit(text_surface_sub2, text_rect3)
                        text_rect2 = text_surface_sub.get_rect(center=(WIDTH / 2, 100))
                        screen.blit(text_surface_sub, text_rect2)
                        pygame.display.flip()
                        time.sleep(10)
                        P1.move(player_pos,int(attack_count))
                    Monster_SPEED+=0.1*2
                    if Monster_HP == 6:
                        Monster_SPEED=1.2*2
                    if Monster_HP == 5:
                        Monster_SPEED=2*2
                    player_speed = 2.5*Monster_SPEED
                frame_count += 2
                clock.tick(60)
