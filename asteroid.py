from circleshape import CircleShape
import pygame
from constants import *
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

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
        self.velocity 
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            angle = random.uniform(20, 50)
            vector_a = self.velocity.rotate(angle)
            vector_b = self.velocity.rotate(-angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            current_pos = self.position
            small_one = Asteroid(self.position.x, self.position.y, new_radius)
            small_two = Asteroid(self.position.x, self.position.y, new_radius)
            small_one.velocity = vector_a * 1.2
            small_two.velocity = vector_b * 1.2
