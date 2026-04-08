import pygame
import random
import os


pygame.init()

WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Project Mandiri - PBO")

clock = pygame.time.Clock()


def load_image(name, size):
        img = pygame.image.load(name).convert_alpha()
        return pygame.transform.scale(img, size)

latar_img = load_image("latar.png", (WIDTH, HEIGHT))
player_img = load_image("player.png", (80, 100))
makanan_img = load_image("makanan.png", (50, 50))
sampah_img = load_image("sampah.png", (50, 50))

pixel_font_path = "font.ttf"
if os.path.exists(pixel_font_path):
    font_score = pygame.font.Font(pixel_font_path, 30)
    font_gameover = pygame.font.Font(pixel_font_path, 70)


class Platform:
    def __init__(self):
        self.height = 100
        self.rect = pygame.Rect(0, HEIGHT - self.height, WIDTH, self.height)
        self.color = (34, 177, 76)

    def draw(self):
        pygame.draw.rect(screen, self.color, self.rect)


class Player:
    def __init__(self):
        self.image = player_img
        self.rect = self.image.get_rect()
        self.rect.midbottom = (WIDTH // 2, HEIGHT - 100)
        self.speed = 10

    def move(self, keys, game_over):
        if not game_over:
            if (keys[pygame.K_a] or keys[pygame.K_LEFT]) and self.rect.left > 0:
                self.rect.x -= self.speed
            if (keys[pygame.K_d] or keys[pygame.K_RIGHT]) and self.rect.right < WIDTH:
                self.rect.x += self.speed

    def draw(self):
        screen.blit(self.image, self.rect)


class Item:
    def __init__(self, image, is_good):
        self.image = image
        self.is_good = is_good
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, WIDTH - self.rect.width)
        self.rect.y = -self.rect.height
        self.speed = random.randint(4, 7)

    def update(self):
        self.rect.y += self.speed

    def draw(self):
        screen.blit(self.image, self.rect)


platform = Platform()
player = Player()
items = []
score = 0
game_over = False
running = True

SPAWN_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(SPAWN_EVENT, 800)


while running:
    screen.blit(latar_img, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == SPAWN_EVENT and not game_over:
            if random.random() < 0.7:
                items.append(Item(makanan_img, True))
            else:
                items.append(Item(sampah_img, False))

    keys = pygame.key.get_pressed()
    player.move(keys, game_over)

    for item in items[:]:
        if not game_over:
            item.update()

        if player.rect.colliderect(item.rect):
            if item.is_good:
                score += 1
                items.remove(item)
            else:
                game_over = True

        elif item.rect.top > HEIGHT:
            items.remove(item)

    for item in items:
        item.draw()

    platform.draw()
    player.draw()

    score_shadow = font_score.render(f"SCORE: {score}", True, (50, 50, 50))
    score_text = font_score.render(f"SCORE: {score}", True, (255, 255, 255))
    screen.blit(score_shadow, (22, 22))
    screen.blit(score_text, (20, 20))

    if game_over:
        go_shadow = font_gameover.render("GAME OVER", True, (50, 0, 0))
        go_text = font_gameover.render("GAME OVER", True, (255, 255, 255))

        shadow_rect = go_shadow.get_rect(center=(WIDTH // 2 + 4, HEIGHT // 2 + 4))
        text_rect = go_text.get_rect(center=(WIDTH // 2, HEIGHT // 2))

        screen.blit(go_shadow, shadow_rect)
        screen.blit(go_text, text_rect)

        if keys[pygame.K_ESCAPE]:
            running = False

    pygame.display.update()
    clock.tick(60)

pygame.quit()