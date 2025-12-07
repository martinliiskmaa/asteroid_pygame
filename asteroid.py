import pygame
from circleshape import CircleShape
from constants import *
import random
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            splitting = random.uniform(20, 50)
            first_new = self.velocity.rotate(splitting)
            second_new = self.velocity.rotate(-splitting)
            new_radius = self.radius - ASTEROID_MIN_RADIUS

            first_small = Asteroid(self.position.x,self.position.y ,new_radius)
            first_small.velocity = first_new * 1.2

            second_small = Asteroid(self.position.x, self.position.y , new_radius)
            second_small.velocity = second_new * 1.2