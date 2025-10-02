from pygame import *
from random import randint
from time import time as tm
from time import sleep

run = True
finish = False

mixer.init()
font.init()
font2 = font.SysFont(None, 40)

lost = 0
kill = 0

lose_txt = font2.render('Пропущено: ' + str(lost), 1, (255,255,255))
win_txt = font2.render('Счёт: ' + str(kill), 1, (255,255,255))
YOU_LOSE = font2.render('ТЫ ПРОИГРАЛ!', 1, (230, 0, 0))
YOU_WIN = font2.render('ТЫ ВЫИГРАЛ!', 1, (0, 230, 0))
restarting = font2.render('ПЕРЕЗАПУСК', 1, (255, 255, 255))
reloading = font2.render('Подождите, перезарядка.', 1, (255, 255, 100))

clock = time.Clock()
FPS = 60

mixer.music.load('space.ogg')
mixer.music.play()

fire = mixer.Sound('fire.ogg')

win_width = 1000
win_height = 800

window = display.set_mode((win_width, win_height))
display.set_caption('Space')

background = transform.scale(image.load('galaxy.jpg'), (win_width, win_height))

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed, scalex,scaley):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (scalex, scaley))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
        self.angle = 0
        self.rotatespd = 2
        self.originalimg = transform.scale(image.load(player_image), (scalex, scaley))

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed

    def fire(self):
        fire.play()
        bullet = Bullet('bullet.png', self.rect.centerx, self.rect.top, -15, 15, 20)
        bullets.add(bullet)

class Enemy(GameSprite):
    def update(self):
        global lost
        self.rect.y += self.speed
        if self.rect.y > win_height:
            self.rect.x = randint(80, win_width - 80)
            self.rect.y = 0
            self.speed = randint(1,3)
            lost += 1

class Asteroid(GameSprite):
    def update(self):
        self.rect.y += self.speed
        self.rect.x += self.speed // 2
        self.angle = (self.angle + self.rotatespd) % 360
        self.image = transform.rotate(self.originalimg, self.angle)

        if self.rect.y > win_height:
            self.rect.x = randint(80, win_width - 80)
            self.rect.y = -80
            self.speed = randint(2,4)
            angle = 0
            return(True)

class Bullet(GameSprite):
    def update(self):
        if self.rect.y > 0:
            self.rect.y += self.speed
        else:
            self.kill()

player = Player('rocket.png', (win_width - 80) // 2, win_height - 100, 7, 70, 100)
asteroid = Asteroid('asteroid.png', randint(80, win_width - 80), -80, randint(2,4), 70, 70)
asteroids = sprite.Group()
asteroids.add(asteroid)

monster1 = Enemy('ufo.png', randint(80, win_width - 80), 0, randint(1,3), 100, 70)
monster2 = Enemy('ufo.png', randint(80, win_width - 80), 0, randint(1,3), 100, 70)
monster3 = Enemy('ufo.png', randint(80, win_width - 80), 0, randint(1,3), 100, 70)
monster4 = Enemy('ufo.png', randint(80, win_width - 80), 0, randint(1,3), 100, 70)
monster5 = Enemy('ufo.png', randint(80, win_width - 80), 0, randint(1,3), 100, 70)

monsters = sprite.Group()
monsters.add(monster1)
monsters.add(monster2)
monsters.add(monster3)
monsters.add(monster4)
monsters.add(monster5)

bullets = sprite.Group()

reload_ = False
num_fire = 0

go = False
end = tm()
start = tm()
while run:
    for events in event.get():
        if events.type == QUIT:
            run = False
        if not reload_:
            if num_fire < 5:
                if events.type == KEYDOWN:
                    if events.key == K_SPACE:
                        player.fire()
                        num_fire += 1
            else:
                reload_ = True
                time_start = tm()
        else:
            time_end = tm()
            if time_end - time_start >= 1.5:
                num_fire = 0
                reload_ = False

    if not finish:
        window.blit(background, (0, 0))
        if reload_:
            window.blit(reloading, (win_width - 700, win_height - 160))
        lose_txt = font2.render('Пропущено: ' + str(lost), 1, (255,255,255))
        win_txt = font2.render('Счёт: ' + str(kill), 1, (255,255,255))

        if lost >= 5:
            finish = True
            window.blit(YOU_LOSE, ((win_width - 80) // 2, (win_height - 80) // 2))
            window.blit(restarting, ((win_width - 80) // 2, (win_height - 80) // 2 + 50))

        if kill >=  20:
            finish = True
            window.blit(YOU_WIN, ((win_width - 80) // 2, (win_height - 80) // 2))
            window.blit(restarting, ((win_width - 80) // 2, (win_height - 80) // 2 + 50))

        window.blit(lose_txt, (0,0))
        window.blit(win_txt, (0,40))

        if end - start >= 3 or go:
            if randint(1,3) == 2 or go:
                if asteroid.update():
                    go = False
                    start = tm()
                else:
                    go = True
            else:
                start = tm()
        else:
            end = tm()

            
        asteroid.reset()
        player.update()
        player.reset()

        monsters.update()
        monsters.draw(window)

        bullets.update()
        bullets.draw(window)

        monster_list = sprite.groupcollide(monsters, bullets, True, True)
        for monster in monster_list:
            kill += 1
            monster6 = Enemy('ufo.png', randint(80, win_width - 80), 0, randint(1,3), 100, 70)
            monsters.add(monster6)

        ship_list = sprite.spritecollide(player, monsters, False)
        asteroid_list = sprite.spritecollide(player, asteroids, False)

        for i in ship_list:
            finish = True
            window.blit(YOU_LOSE, ((win_width - 80) // 2, (win_height - 80) // 2))
            window.blit(restarting, ((win_width - 80) // 2, (win_height - 80) // 2 + 50))

        for i in asteroid_list:
            finish = True
            window.blit(YOU_LOSE, ((win_width - 80) // 2, (win_height - 80) // 2))
            window.blit(restarting, ((win_width - 80) // 2, (win_height - 80) // 2 + 50))

    clock.tick(FPS)
    display.update()

    if finish:
        sleep(2)
        
        monster1 = Enemy('ufo.png', randint(80, win_width - 80), 0, randint(1,3), 100, 70)
        monster2 = Enemy('ufo.png', randint(80, win_width - 80), 0, randint(1,3), 100, 70)
        monster3 = Enemy('ufo.png', randint(80, win_width - 80), 0, randint(1,3), 100, 70)
        monster4 = Enemy('ufo.png', randint(80, win_width - 80), 0, randint(1,3), 100, 70)
        monster5 = Enemy('ufo.png', randint(80, win_width - 80), 0, randint(1,3), 100, 70)

        monsters = sprite.Group()
        monsters.add(monster1)
        monsters.add(monster2)
        monsters.add(monster3)
        monsters.add(monster4)
        monsters.add(monster5)
        
        player = Player('rocket.png', (win_width - 80) // 2, win_height - 100, 7, 70, 100)
        bullets = sprite.Group()
        asteroid = Asteroid('asteroid.png', randint(80, win_width - 80), -80, randint(2,4), 70, 70)

        asteroids = sprite.Group()
        asteroids.add(asteroid)

        kill = 0
        lost = 0
        reload_ = False
        num_fire = 0

        finish = False