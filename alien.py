import pygame
from pygame.image import load
from random import randint
class Alien:
	def __init__(self):
		self.alien_img = load('Images/alien.png')
		self.alien_x = 450
		self.alien_y = 100
		self.alien_x_move = 0.5
		self.alien_y_move = 20

	def draw_alien(self, screen):
		screen.blit(self.alien_img, (self.alien_x, self.alien_y))

	def move(self):
		self.alien_x += self.alien_x_move
		if self.alien_x > 767:
			self.alien_x_move = -1
			self.alien_y += self.alien_y_move
		elif self.alien_x < 0:
			self.alien_x_move = 1
			self.alien_y += self.alien_y_move

	def respawn(self):
		self.alien_x = randint(20, 760)
		self.alien_y = randint(20, 200)


