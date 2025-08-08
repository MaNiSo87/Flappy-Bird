import random
import pygame
import config
import brain



class Player:
    def __init__(self):
        self.x, self.y = 50, 200
        self.rect = pygame.Rect(self.x, self.y, 20, 20)
        self.color = random.randint(100, 255), random.randint(100, 255), random.randint(100, 255)
        self.vel = 0
        self.flap = False
        self.alive = True

    def draw(self, window):
        if config.pipes != []:
            line_color = (255, 0, 0)
            pipe = config.pipes[0]

            pygame.draw.line(window, line_color, (self.x+10, self.y+10), (pipe.x, self.y+10))
            pygame.draw.line(window, line_color, (self.x+10, self.y+10), (self.x+10, pipe.top_height))
            pygame.draw.line(window, line_color, (self.x+10, self.y+10), (self.x+10, pipe.top_height+125))

        pygame.draw.rect(window, self.color, self.rect)

    def ground_collision(self, ground):
        return pygame.Rect.colliderect(self.rect, ground)

    def sky_collision(self):
        return bool(self.rect.y < 30)

    def pipe_collision(self):
        for p in config.pipes:
            return pygame.Rect.colliderect(self.rect, p.top_rect) or \
                   pygame.Rect.colliderect(self.rect, p.bottom_rect)

    def update(self, ground):
        if not (self.ground_collision(ground) or self.pipe_collision()):
            # Gravity
            self.vel += 0.25
            self.rect.y += self.vel
            if self.vel > 5:
                self.vel = 5
        else:
            self.alive = False
            self.flap = False
            self.vel = 0

        self.x = self.rect.x
        self.y = self.rect.y

    def bird_flap(self):
        if not self.flap and not self.sky_collision():
            self.flap = True
            self.vel = -5
        if self.vel >= 3:
            self.flap = False

    def think(self, i, pipe_data, brain_instance):
        jump = brain_instance.what_move(i, pipe_data)
        if jump:
            self.bird_flap()
    
    def update_live_players(self, i, pipe_data, brain_instance):
        if self.alive:
            self.think(i, pipe_data, brain_instance)
            self.draw(config.window)
            self.update(config.ground)
