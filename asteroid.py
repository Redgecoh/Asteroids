from constants import LINE_WIDTH
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS
from logger import log_event

import pygame
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
         self.position += self.velocity * dt 

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            first_vel = self.velocity.rotate(angle)
            second_vel = self.velocity.rotate(-angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            first = Asteroid(self.position.x, self.position.y, new_radius)
            first.velocity = first_vel * 1.2
            second = Asteroid(self.position.x, self.position.y, new_radius)
            second.velocity = second_vel * 1.2