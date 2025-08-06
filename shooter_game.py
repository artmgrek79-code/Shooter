#Создай собственный Шутер!
from pygame import *
from random import *
from time import time as tm

#создай окно игры
window = display.set_mode((700,500))
display.set_caption('Шутер')
#задай фон сцены
background = transform.scale(image.load('fon.jpg'),(700,500))
#создай 2 спрайта и размести их на сцене
clock = time.Clock()
#обработай событие «клик по кнопке "Закрыть окно"»
game = True

mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()
fire_ = mixer.Sound('fire.ogg')


class GameSprite(sprite.Sprite):
    def __init__(self,player_image,player_x,player_y,player_speed,w,h):
        super().__init__()
        self.image = transform.scale(image.load(player_image),(w,h))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):  #нужен для отрисовки экземляра на экране
        window.blit(self.image,(self.rect.x,self.rect.y))



class Player(GameSprite):
    def update(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_a] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys_pressed[K_d] and self.rect.x < 600:
            self.rect.x += self.speed
    
    def fire(self):
        bullut = Bullet('strela.png',self.rect.centerx,self.rect.top,-10,30,60)
        grp_bul.add(bullut)

class Enemy(GameSprite):
    def update(self):
        global propusk
        self.rect.y += self.speed
        if self.rect.y >= 500:
            self.rect.y = -80
            self.rect.x = randint(0,600)
            propusk += 1

class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y <= 0:
            self.kill()
        
class Stones(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y >= 500:
            self.rect.y = -80
            self.rect.x = randint(0,600)



player = Player('steve.png',100,400,5,100,100)
zombies = sprite.Group()
grp_bul = sprite.Group()
grp_stn = sprite.Group()
for z in range(5):
    zombie = Enemy('zombie.png',randint(0,600),-80,randint(1,3),80,80)
    zombies.add(zombie)
for s in range(3):
    stone = Stones('stone.png',randint(0,600),-80,randint(1,2),80,80)
    grp_stn.add(stone)

finish = False
font.init()
font1 = font.SysFont('Arial',70)
win = font1.render('YOU WIN!',True,(157, 237, 165))
lose = font1.render('YOU LOSE!!!',True,(255, 3, 3))

font2 = font.SysFont('Arial',25)


font3 = font.SysFont('Arial',45)
wait = font3.render('Wait, reload',True,(255,0,0))

propusk = 0
death = 0
num_fire = 0
rel_time = False



while game:

    for e in event.get(): #возвращает список действий пользовотеля 
        if e.type == QUIT:
            game = False
        if e.type == KEYDOWN:
            if e.key == K_SPACE:
                if num_fire < 5 and rel_time == False:
                    player.fire()
                    fire_.play()
                    num_fire += 1
                if num_fire >= 5 and rel_time == False:
                    rel_time = True
                    start = tm()
    if finish != True:
        window.blit(background,(0,0))
        player.update()
        zombies.draw(window)
        zombies.update()
        player.reset()
        grp_bul.draw(window)
        grp_bul.update()
        grp_stn.draw(window)
        grp_stn.update()
        if rel_time == True:
            new_time = tm()
            if new_time - start < 3:
                window.blit(wait,(340,450))
            else:
                num_fire = 0
                rel_time = False
        death1 = font2.render('Счёт:'+str(death),True,(255,255,255))
        propusk1 = font2.render('Пропущено:'+str(propusk),True,(255,255,255))
        window.blit(death1,(20,20))
        window.blit(propusk1,(0,0))
    sprites_list = sprite.groupcollide(zombies,grp_bul,True,True)
    for i in sprites_list:
        death += 1
        zombie = Enemy('zombie.png',randint(0,600),-80,randint(1,3),80,80)
        zombies.add(zombie)


    if death >= 10:
        #Продолжить здесь
        window.blit(win,(240,240))
        finish = True

        

    if sprite.spritecollide(player, zombies,False) or propusk > 3 or sprite.spritecollide(player, grp_stn,False):
        window.blit(lose,(240,240))
        finish = True

        
        

    display.update()
    clock.tick(60)