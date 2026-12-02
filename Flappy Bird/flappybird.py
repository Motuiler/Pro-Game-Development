import random
import pygame
pygame.init()

WIDTH=864
HEIGHT=936

window=pygame.display.set_mode((WIDTH,HEIGHT))
background=pygame.image.load(r'C:\Users\Ekaansh\Desktop\Coding Jetlearn\Pro Game Development\Flappy Bird\assets\background.png')
ground=pygame.image.load(r'C:\Users\Ekaansh\Desktop\Coding Jetlearn\Pro Game Development\Flappy Bird\assets\infinite.png')

flying=False
gameover=False
pipegap=165
pipetime=1500
lastpipe=pygame.time.get_ticks()-pipetime
score=0
passingpipe=False
font=pygame.font.SysFont('Arial',50,True,True)


class Pipes(pygame.sprite.Sprite):
    def __init__(self,x,y,pos):
        super().__init__()
        pipe=pygame.image.load(r'C:\Users\Ekaansh\Desktop\Coding Jetlearn\Pro Game Development\Flappy Bird\assets\pipe.png')
        self.image=pipe
        self.rect=self.image.get_rect()
        if pos==1:
            self.image=pygame.transform.flip(self.image,False,True)
            self.rect.bottomleft=x,y-pipegap//2
        elif pos==-1:
            self.rect.topleft=x,y+pipegap//2

    def update(self):
        self.rect.x=self.rect.x-scrollspeed
        if self.rect.right<0:
            self.kill()

class Bird(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        bird1=pygame.image.load(r'C:\Users\Ekaansh\Desktop\Coding Jetlearn\Pro Game Development\Flappy Bird\assets\bird1.png')
        bird2=pygame.image.load(r'C:\Users\Ekaansh\Desktop\Coding Jetlearn\Pro Game Development\Flappy Bird\assets\bird2.png')
        bird3=pygame.image.load(r'C:\Users\Ekaansh\Desktop\Coding Jetlearn\Pro Game Development\Flappy Bird\assets\bird3.png')
        self.birds=[bird1,bird2,bird3]
        self.index=0
        self.image=self.birds[self.index]
        self.rect=self.image.get_rect()
        self.rect.center=x,y
        self.counter=0
        self.velocity=0
        self.click=False

    def update(self):
        #Gravity
        if flying:
            self.velocity=self.velocity+0.5
            if self.velocity>8:
                self.velocity=8
            if self.rect.bottom<768:
                self.rect.y=self.rect.y+self.velocity

        #Bird Movement
        if not gameover:
            if pygame.mouse.get_pressed()[0]==1 and self.click==False:
                self.velocity=-10
                self.click=True

            if pygame.mouse.get_pressed()[0]==0:
                self.click=False

            #Bird Flying Animation
            self.counter=self.counter+1
            limit=5
            if self.counter>limit:
                self.counter=0
                self.index=self.index+1
                if self.index==len(self.birds):
                    self.index=0
            self.image=self.birds[self.index]
            self.image=pygame.transform.rotate(self.birds[self.index],self.velocity*-2)
        else:
            self.image=pygame.transform.rotate(self.birds[self.index],-45)

class Restart(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.image=pygame.image.load(r'C:\Users\Ekaansh\Desktop\Coding Jetlearn\Pro Game Development\Flappy Bird\assets\restart.png')
        self.rect=self.image.get_rect()
        self.rect.center=x,y


def showscore():
    scoretext=font.render(str(score),True,'Black')
    window.blit(scoretext,(WIDTH/2-scoretext.get_width()/2,75))

groupbirds=pygame.sprite.Group()
bird=Bird(50,HEIGHT/2)
groupbirds.add(bird)     

grouppipes=pygame.sprite.Group()

grouprestart=pygame.sprite.Group()
button=Restart(WIDTH/2,HEIGHT/2)
grouprestart.add(button)

clock=pygame.time.Clock()
fps=60
scrollspeed=5
groundpos=0
run=True
while run:
    clock.tick(fps)
    window.blit(background,(0,0))
    grouppipes.draw(window)
    window.blit(ground,(groundpos,768))
    groupbirds.draw(window)
    groupbirds.update()
    showscore()

    if pygame.sprite.groupcollide(groupbirds,grouppipes,False,False) or bird.rect.top<0:
        gameover=True

    if gameover:
        grouprestart.draw(window)

    if not gameover and flying==True:
        groundpos=groundpos-scrollspeed
        if abs(groundpos)>35:
            groundpos=0

        timenow=pygame.time.get_ticks()
        if timenow-lastpipe>=pipetime:
            pipeheight=random.randint(-100,100)
            top=Pipes(WIDTH,HEIGHT/2+pipeheight,1)
            bottom=Pipes(WIDTH,HEIGHT/2+pipeheight,-1)
            grouppipes.add(top)
            grouppipes.add(bottom)
            lastpipe=timenow

        if len(grouppipes)>0:
            if groupbirds.sprites()[0].rect.left>grouppipes.sprites()[0].rect.left \
            and groupbirds.sprites()[0].rect.right<grouppipes.sprites()[0].rect.right \
            and passingpipe==False:
                passingpipe=True
            if passingpipe:
                if groupbirds.sprites()[0].rect.left>grouppipes.sprites()[0].rect.right:
                    score=score+1
                    passingpipe=False
    grouppipes.update()

    #Check if the bird has hit the ground
    if bird.rect.bottom>=768:
        flying=False
        gameover=True

    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
            pygame.quit()
        if event.type==pygame.MOUSEBUTTONDOWN and not flying and not gameover:
            flying=True
    
    pygame.display.update()