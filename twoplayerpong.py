import pygame, sys, os

from time import sleep

#CURDIR = os.getcwd()

pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
clock.tick(100)
black = 0, 0, 0
#module init end
raccoon = pygame.image.load("/Users/wawa/Desktop/Games/raccoon.png")
raccoon = pygame.transform.scale(raccoon, (90, 90))
raccoonrect = raccoon.get_rect()
raccoonrect.center = (640, 360)
#print(raccoonrect)
velocity = [1,1]
raccoon = pygame.transform.flip(raccoon,True,False)
font = pygame.font.Font(None, 80)
leftscore = 0
rightscore = 0

#background = 
#file init end
#gameplay init end

def positionsetup():
    global bouncebar, enemybar
    bouncebar = [10, 50, 20, 100]
    enemybar = [1250, 50, 20, 100]
positionsetup()


def scoreupdater():
	lefttext = font.render(str(leftscore), False, (255, 255, 255))
	righttext = font.render(str(rightscore), False, (255, 255, 255))
	lefttextrect = lefttext.get_rect()
	righttextrect = righttext.get_rect()
	righttextrect.left = 1220
	screen.blit(lefttext, lefttextrect)
	screen.blit(righttext, righttextrect)


def blitting():
	screen.fill(black)
	pygame.draw.rect(screen,(255, 255, 255),bouncebar)
	pygame.draw.rect(screen,(255, 255, 255),enemybar)
	screen.blit(raccoon, raccoonrect)
	scoreupdater()
	pygame.display.flip()
	
	
def dead():
	screen.fill(black)
	deathtext = font.render("U ded", False, (255, 255, 255))
	deathtextrect = deathtext.get_rect()
	screen.blit(deathtext, deathtextrect)
	pygame.display.flip()
	sleep(1)
	positionsetup()
	raccoonrect.center = (640, 360)
	
	
while True:
	for event in pygame.event.get():
		if event.type == pygame.QUIT: sys.exit()

	raccoonrect = raccoonrect.move(velocity)
	
	keylist = pygame.key.get_pressed()
	if keylist[pygame.K_w] and bouncebar[1] > 10:
		bouncebar[1] -= 2
	if keylist[pygame.K_s] and bouncebar[1] < 570:
		bouncebar[1] += 2
	if keylist[pygame.K_UP] and enemybar[1] > 10:
		enemybar[1] -= 2
	if keylist[pygame.K_DOWN] and enemybar[1] < 570:
		enemybar[1] += 2
	if keylist[pygame.K_r]:
		leftscore = rightscore = 0
	
	if raccoonrect.left < 0 or raccoonrect.right > 1280:
		print("u died")
		if raccoonrect.left < 0:
			rightscore += 1
		else:
			leftscore += 1
		dead()
		
	if raccoonrect.right > 1280:
		velocity[0] = -velocity[0]
		raccoon = pygame.transform.flip(raccoon,True,False)
	if raccoonrect.top < 0 or raccoonrect.bottom > 720:
		velocity[1] = -velocity[1]
	if raccoonrect.colliderect(pygame.Rect(bouncebar)) and velocity[0] < 0:
		velocity[0] = -velocity[0]
		raccoon = pygame.transform.flip(raccoon,True,False)
	if raccoonrect.colliderect(pygame.Rect(enemybar)) and velocity[0] > 0:
		velocity[0] = -velocity[0]
		raccoon = pygame.transform.flip(raccoon,True,False)	
	blitting()
	
sys.exit()




