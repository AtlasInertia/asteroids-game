from circleshape import CircleShape
import pygame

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
