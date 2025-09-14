import random
import pygame

from constants import *
from circleshape import CircleShape

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)


    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)


    def update(self, dt):
        self.position += self.velocity * dt


    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        random_angle = random.uniform(20, 50)

        asteroid1 = Asteroid(self.position[0], self.position[1], new_radius)
        new_velocity1 = self.velocity.rotate(random_angle)
        asteroid1.velocity = new_velocity1 * ASTEROID_SPLIT_SPEED_MULTIPLIER

        asteroid2 = Asteroid(self.position[0], self.position[1], new_radius)
        new_velocity2 = self.velocity.rotate(-random_angle)
        asteroid2.velocity = new_velocity2 * ASTEROID_SPLIT_SPEED_MULTIPLIER
