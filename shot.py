import pygame
from circleshape import CircleShape
from constants import *

class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)


    def draw(self, screen):
        self.screen = screen
        self.color = (255,255,255)
        pygame.draw.circle(
            self.screen, 
            self.color, 
            self.position, 
            self.radius, 
            width=2
            )

    def update(self, dt):
        self.position += (self.velocity * dt)

