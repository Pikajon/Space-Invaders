import pygame
from pygame.image import load
from copy import copy
class UFO:
	def __init__(self):
		self.ufo_img = load('Images/ufo.png')
		self.ufo_x = 100
		self.ufo_y = 450
		self.ufo_x_move = 0
		self.bullet_img = load('Images/bullet.png')
		self.bullet_x = 0
		self.bullet_y = 480
		self.bullet_y_move = 3
		self.bullet_ready = True

	def draw_ufo(self, screen):
		screen.blit(self.ufo_img, (self.ufo_x, self.ufo_y))

	def move_and_shoot(self, event, screen):
		if event.type == pygame.KEYDOWN:
			if event.key == pygame.K_LEFT:
				self.ufo_x_move = -0.75
			if event.key == pygame.K_RIGHT:
				self.ufo_x_move = 0.75
			if event.key == pygame.K_UP:
				if self.bullet_ready:
					self.bullet_ready = False
				self.bullet_x = copy(self.ufo_x)

		if event.type == pygame.KEYUP:
			if event.key == pygame.K_LEFT:
				self.ufo_x_move = 0
			if event.key == pygame.K_RIGHT:
				self.ufo_x_move = 0
		#Keydown means move or shoot in direction, keyup stops it.
		self.ufo_x += self.ufo_x_move

		if self.ufo_x <= 0:
			self.ufo_x = 0
		elif self.ufo_x >= 767:
			self.ufo_x = 767

		if self.bullet_ready == False:
			self.bullet_y -= self.bullet_y_move
			screen.blit(self.bullet_img, (self.bullet_x, self.bullet_y))

		if self.bullet_y <= 0:
			self.bullet_ready = True
			self.bullet_y = self.ufo_y







