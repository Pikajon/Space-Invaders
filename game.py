import pygame
from ufo import UFO
from alien import Alien

pygame.init()

ufo = UFO()
num_aliens = int(input("How many aliens do you want?"))
aliens = [Alien for i in range(num_aliens)]
score = 0
lives = 3
font = (pygame.font.Font("freesansbold.ttf", 30))

running = True
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Space Invaders")
icon = pygame.image.load('Images/ufo.png')
pygame.display.set_icon(icon)

def show_score():
	score_text = font.render("Score: " + str(score), True, (255, 255, 255))
	screen.blit(score_text, (10, 10))

def collision(bullet_x, bullet_y, alien_x, alien_y):

	if bullet_x >= alien_x - 16 and bullet_x <= alien_x + 16:
		if bullet_y >= alien_y - 16 and bullet_y <= alien_y + 16:
			return True
	else:
		return False

while running:
	screen.fill((0, 0, 0))
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			running = False
		else:
			ufo.move_and_shoot(event, screen)

	for alien in aliens:
		alien.move()
		alien.draw_alien(screen)
		show_score()
		hit_bullet = collision(ufo.bullet_x, ufo.bullet_y, alien.alien_x, alien.alien_y)
		if hit_bullet == True:
			score += 1
			alien.respawn()
		if alien.alien_y >= 300:
			lives -= 1
			alien.respawn()

	ufo.draw_ufo(screen)
	pygame.display.update()



