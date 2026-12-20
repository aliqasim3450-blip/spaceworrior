import pygame
import random
import math

pygame.init()
pygame.mixer.init()
#background music
pygame.mixer.music.load("assets/sound/background.mp3")
pygame.mixer.music.set_volume(0.45)
pygame.mixer.music.play(-1)

#game main assest sound like billet and enemy down


shoot_sound = pygame.mixer.Sound("assets/sound/shoot.mp3")
enemy_down_sound = pygame.mixer.Sound("assets/sound/enemy_down.mp3")

shoot_sound.set_volume(0.20)
enemy_down_sound.set_volume(0.20)

health_pickup = pygame.mixer.Sound("assets/sound/health_pickup.mp3")
plane_damage = pygame.mixer.Sound("assets/sound/plane_damage.mp3")

health_pickup.set_volume(0.20)
plane_damage.set_volume(0.20)


# Window settings
WIDTH = 800
HEIGHT = 600
FPS = 60

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Spaceworrior")
clock = pygame.time.Clock()

# Fonts
font_small = pygame.font.SysFont("arial", 18, True)
font_medium = pygame.font.SysFont("arial", 28, True)
font_big = pygame.font.SysFont("arial", 56, True)
font_title = pygame.font.SysFont("arial", 80, True)

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (235, 55, 55)
GREEN = (60, 220, 90)
YELLOW = (255, 225, 60)
ORANGE = (255, 150, 40)
CYAN = (80, 230, 255)
PINK = (255, 90, 200)
PURPLE = (160, 80, 220)
GRAY = (150, 150, 165)
DARK_GRAY = (50, 50, 65)

# Enemy setup
ENEMY_TYPES = {
    "scout": {"hp": 1, "speed": 3.5, "points": 10, "shoot_delay": 0},
    "fighter": {"hp": 3, "speed": 2, "points": 25, "shoot_delay": 100},
    "tank": {"hp": 6, "speed": 1.2, "points": 50, "shoot_delay": 90},
}


def make_player_image():
    img = pygame.Surface((60, 70), pygame.SRCALPHA)
    wings = [(0, 62), (22, 30), (38, 30), (60, 62), (38, 54), (22, 54)]
    body = [(30, 0), (42, 30), (38, 62), (22, 62), (18, 30)]
    pygame.draw.polygon(img, (50, 110, 230), wings)
    pygame.draw.polygon(img, (30, 70, 170), wings, 2)
    pygame.draw.polygon(img, (215, 225, 245), body)
    pygame.draw.polygon(img, (120, 130, 160), body, 2)
    pygame.draw.polygon(img, RED, [(0, 62), (6, 48), (12, 56)])
    pygame.draw.polygon(img, RED, [(60, 62), (54, 48), (48, 56)])
    pygame.draw.ellipse(img, CYAN, (24, 20, 12, 20))
    pygame.draw.ellipse(img, WHITE, (27, 23, 4, 8))
    pygame.draw.rect(img, GRAY, (24, 58, 12, 8))
    return img


def make_scout_image():
    img = pygame.Surface((44, 44), pygame.SRCALPHA)
    pygame.draw.polygon(img, (190, 40, 50), [(0, 4), (14, 16), (10, 30)])
    pygame.draw.polygon(img, (190, 40, 50), [(44, 4), (30, 16), (34, 30)])
    body = [(22, 44), (8, 10), (22, 18), (36, 10)]
    pygame.draw.polygon(img, RED, body)
    pygame.draw.polygon(img, (120, 20, 30), body, 2)
    pygame.draw.circle(img, YELLOW, (22, 20), 5)
    pygame.draw.circle(img, BLACK, (22, 21), 2)
    return img


def make_fighter_image():
    img = pygame.Surface((58, 58), pygame.SRCALPHA)
    wing_left = [(0, 8), (20, 22), (18, 40), (4, 30)]
    wing_right = [(58, 8), (38, 22), (40, 40), (54, 30)]
    pygame.draw.polygon(img, (130, 50, 190), wing_left)
    pygame.draw.polygon(img, (130, 50, 190), wing_right)
    body = [(29, 58), (18, 32), (22, 6), (36, 6), (40, 32)]
    pygame.draw.polygon(img, PURPLE, body)
    pygame.draw.polygon(img, (90, 30, 140), body, 2)
    pygame.draw.circle(img, CYAN, (29, 24), 7)
    pygame.draw.circle(img, WHITE, (27, 22), 2)
    pygame.draw.rect(img, ORANGE, (14, 36, 6, 10))
    pygame.draw.rect(img, ORANGE, (38, 36, 6, 10))
    return img


def make_tank_image():
    img = pygame.Surface((80, 66), pygame.SRCALPHA)
    pygame.draw.rect(img, (40, 130, 70), (0, 10, 16, 36), border_radius=4)
    pygame.draw.rect(img, (40, 130, 70), (64, 10, 16, 36), border_radius=4)
    pygame.draw.rect(img, (60, 190, 100), (14, 4, 52, 42), border_radius=8)
    pygame.draw.rect(img, (30, 100, 55), (14, 4, 52, 42), 3, border_radius=8)
    pygame.draw.polygon(img, (60, 190, 100), [(26, 46), (40, 66), (54, 46)])
    pygame.draw.polygon(img, (30, 100, 55), [(26, 46), (40, 66), (54, 46)], 2)
    pygame.draw.rect(img, ORANGE, (4, 44, 8, 14))
    pygame.draw.rect(img, ORANGE, (68, 44, 8, 14))
    pygame.draw.circle(img, YELLOW, (40, 24), 10)
    pygame.draw.circle(img, RED, (40, 24), 5)
    return img


def make_boss_image():
    img = pygame.Surface((170, 120), pygame.SRCALPHA)
    big_body = [(85, 120), (40, 72), (8, 18), (50, 36), (85, 8), (120, 36), (162, 18), (130, 72)]
    pygame.draw.polygon(img, (110, 30, 140), big_body)
    pygame.draw.polygon(img, (60, 10, 90), big_body, 3)
    inner_body = [(85, 100), (58, 66), (85, 28), (112, 66)]
    pygame.draw.polygon(img, (180, 70, 200), inner_body)
    pygame.draw.polygon(img, (60, 10, 90), inner_body, 2)
    pygame.draw.rect(img, GRAY, (30, 60, 14, 38), border_radius=3)
    pygame.draw.rect(img, GRAY, (126, 60, 14, 38), border_radius=3)
    pygame.draw.circle(img, RED, (85, 62), 17)
    pygame.draw.circle(img, YELLOW, (85, 62), 10)
    pygame.draw.circle(img, BLACK, (85, 62), 4)
    pygame.draw.polygon(img, ORANGE, [(8, 18), (20, 40), (30, 30)])
    pygame.draw.polygon(img, ORANGE, [(162, 18), (150, 40), (140, 30)])
    return img


player_image = make_player_image()
enemy_images = {
    "scout": make_scout_image(),
    "fighter": make_fighter_image(),
    "tank": make_tank_image(),
}
boss_image = make_boss_image()


def make_background():
    bg = pygame.Surface((WIDTH, HEIGHT))
    for y in range(HEIGHT):
        t = y / HEIGHT
        color = (int(5 + 25 * t), int(5 + 10 * t), int(25 + 60 * t))
        pygame.draw.line(bg, color, (0, y), (WIDTH, y))

    for i in range(10):
        blob = pygame.Surface((300, 300), pygame.SRCALPHA)
        base = random.choice([(150, 50, 200), (50, 100, 230), (220, 60, 140)])
        for radius in range(140, 10, -10):
            alpha = int(4 + (140 - radius) * 0.18)
            pygame.draw.circle(blob, (base[0], base[1], base[2], alpha), (150, 150), radius)
        bg.blit(blob, (random.randint(-100, WIDTH - 200), random.randint(-100, HEIGHT - 200)))
    return bg


def make_planet():
    img = pygame.Surface((160, 100), pygame.SRCALPHA)
    ring_rect = pygame.Rect(5, 38, 150, 26)
    pygame.draw.ellipse(img, (210, 180, 130), ring_rect, 4)
    pygame.draw.circle(img, (200, 110, 60), (80, 50), 36)
    for stripe in range(-24, 30, 12):
        half = int(math.sqrt(36 * 36 - stripe * stripe))
        pygame.draw.line(img, (160, 80, 40), (80 - half, 50 + stripe), (80 + half, 50 + stripe), 4)
    pygame.draw.circle(img, (235, 160, 100), (68, 38), 9)
    pygame.draw.arc(img, (210, 180, 130), ring_rect, math.pi, 2 * math.pi, 4)
    return img


background = make_background()
planet_image = make_planet()
planet_x = 560
planet_y = 80

stars = []
for i in range(120):
    speed = random.choice([1, 2, 3])
    stars.append([random.randint(0, WIDTH), random.randint(0, HEIGHT), speed])


class Bullet:
    def __init__(self, x, y, dx, dy, color, shape, damage):
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
        self.color = color
        self.shape = shape
        self.damage = damage
        if shape == "laser":
            self.rect = pygame.Rect(0, 0, 6, 20)
        else:
            self.rect = pygame.Rect(0, 0, 14, 14)
        self.rect.center = (int(x), int(y))

    def update(self):
        self.x += self.dx
        self.y += self.dy
        self.rect.center = (int(self.x), int(self.y))

    def off_screen(self):
        return self.rect.bottom < 0 or self.rect.top > HEIGHT or self.rect.right < 0 or self.rect.left > WIDTH

    def draw(self):
        if self.shape == "laser":
            pygame.draw.rect(screen, self.color, self.rect, border_radius=3)
            pygame.draw.rect(screen, WHITE, (self.rect.centerx - 1, self.rect.y + 3, 2, self.rect.height - 6))
        else:
            pygame.draw.circle(screen, self.color, self.rect.center, 7)
            pygame.draw.circle(screen, WHITE, self.rect.center, 3)


class Player:
    def __init__(self):
        self.image = player_image
        self.rect = self.image.get_rect()
        self.rect.center = (WIDTH // 2, HEIGHT - 80)
        self.speed = 6

    def move(self, keys):
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += self.speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.rect.y += self.speed
        self.rect.clamp_ip(screen.get_rect())

    def draw(self):
        if invincible_timer > 0 and (invincible_timer // 4) % 2 == 0:
            return
        flame_length = random.randint(12, 28)
        cx = self.rect.centerx
        base_y = self.rect.bottom - 6
        pygame.draw.polygon(screen, ORANGE, [(cx - 9, base_y), (cx, base_y + flame_length), (cx + 9, base_y)])
        pygame.draw.polygon(screen, YELLOW, [(cx - 5, base_y), (cx, base_y + flame_length - 8), (cx + 5, base_y)])
        screen.blit(self.image, self.rect)


class Enemy:
    def __init__(self, kind):
        data = ENEMY_TYPES[kind]
        self.kind = kind
        self.image = enemy_images[kind]
        self.hp = data["hp"]
        self.max_hp = data["hp"]
        self.speed = data["speed"] + level * 0.2
        self.points = data["points"]
        self.shoot_delay = max(45, data["shoot_delay"] - level * 5)
        self.rect = self.image.get_rect()
        self.start_x = random.randint(100, WIDTH - 100)
        self.x = self.start_x
        self.y = -60
        self.timer = random.randint(0, 100)
        self.shoot_timer = random.randint(0, 40)
        self.hit_timer = 0
        self.rect.center = (int(self.x), int(self.y))

    def update(self):
        self.y += self.speed
        self.timer += 1
        if self.hit_timer > 0:
            self.hit_timer -= 1

        if self.kind == "fighter":
            self.x = self.start_x + math.sin(self.timer * 0.05) * 90
        elif self.kind == "scout":
            if player.rect.centerx > self.x:
                self.x += 0.8
            else:
                self.x -= 0.8

        self.rect.center = (int(self.x), int(self.y))

        if self.shoot_delay > 0 and self.rect.bottom > 0:
            self.shoot_timer += 1
            if self.shoot_timer >= self.shoot_delay:
                self.shoot_timer = 0
                self.shoot()

    def shoot(self):
        x = self.rect.centerx
        y = self.rect.bottom
        if self.kind == "fighter":
            enemy_bullets.append(Bullet(x, y, 0, 5, RED, "orb", 10))
        elif self.kind == "tank":
            enemy_bullets.append(Bullet(x, y, -2, 4.5, ORANGE, "orb", 10))
            enemy_bullets.append(Bullet(x, y, 0, 4.5, ORANGE, "orb", 10))
            enemy_bullets.append(Bullet(x, y, 2, 4.5, ORANGE, "orb", 10))

    def draw(self):
        draw_ship(self.image, self.rect, self.hit_timer)
        if self.hp < self.max_hp:
            draw_bar(self.rect.centerx - 22, self.rect.top - 10, 44, 5, self.hp, self.max_hp, RED)


class Boss:
    def __init__(self):
        self.image = boss_image
        self.rect = self.image.get_rect()
        self.max_hp = 40 + level * 20
        self.hp = self.max_hp
        self.x = WIDTH / 2
        self.y = -100
        self.direction = 1
        self.speed = min(2 + level * 0.3, 5)
        self.timer = 0
        self.hit_timer = 0
        self.rect.center = (int(self.x), int(self.y))

    def update(self):
        self.timer += 1
        if self.hit_timer > 0:
            self.hit_timer -= 1

        if self.y < 90:
            self.y += 2
        else:
            self.x += self.direction * self.speed
            half = self.rect.width // 2
            if self.x > WIDTH - half or self.x < half:
                self.direction *= -1
            self.x = max(half, min(WIDTH - half, self.x))

        self.rect.center = (int(self.x), int(self.y))

        if self.y >= 90:
            angry = self.hp < self.max_hp / 2
            spread_delay = 50 if angry else 80
            if self.timer % spread_delay == 0:
                self.shoot_spread(angry)
            if self.timer % 110 == 0:
                self.shoot_aimed()

    def shoot_spread(self, angry):
        if angry:
            angles = range(-60, 61, 20)
        else:
            angles = range(-40, 41, 20)
        for angle in angles:
            rad = math.radians(angle)
            dx = math.sin(rad) * 4
            dy = math.cos(rad) * 4
            enemy_bullets.append(Bullet(self.rect.centerx, self.rect.bottom - 10, dx, dy, PINK, "orb", 10))

    def shoot_aimed(self):
        for gun_x in (self.rect.left + 37, self.rect.right - 37):
            gun_y = self.rect.bottom - 20
            angle = math.atan2(player.rect.centery - gun_y, player.rect.centerx - gun_x)
            dx = math.cos(angle) * 6
            dy = math.sin(angle) * 6
            enemy_bullets.append(Bullet(gun_x, gun_y, dx, dy, YELLOW, "orb", 12))

    def draw(self):
        draw_ship(self.image, self.rect, self.hit_timer)


class HealthPack:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.rect = pygame.Rect(0, 0, 26, 26)
        self.rect.center = (x, y)

    def update(self):
        self.y += 2
        self.rect.center = (int(self.x), int(self.y))

    def draw(self):
        pulse = int(math.sin(pygame.time.get_ticks() * 0.008) * 2)
        pygame.draw.circle(screen, GREEN, self.rect.center, 13 + pulse)
        pygame.draw.circle(screen, WHITE, self.rect.center, 13 + pulse, 2)
        pygame.draw.rect(screen, WHITE, (self.rect.centerx - 2, self.rect.centery - 7, 4, 14))
        pygame.draw.rect(screen, WHITE, (self.rect.centerx - 7, self.rect.centery - 2, 14, 4))


class Explosion:
    def __init__(self, x, y, amount):
        self.particles = []
        for i in range(amount):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(1, 6)
            color = random.choice([YELLOW, ORANGE, RED, WHITE])
            life = random.randint(20, 40)
            self.particles.append([x, y, math.cos(angle) * speed, math.sin(angle) * speed, life, color])

    def update(self):
        for p in self.particles:
            p[0] += p[2]
            p[1] += p[3]
            p[4] -= 1
        self.particles = [p for p in self.particles if p[4] > 0]

    def is_done(self):
        return len(self.particles) == 0

    def draw(self):
        for p in self.particles:
            radius = max(1, p[4] // 8)
            pygame.draw.circle(screen, p[5], (int(p[0]), int(p[1])), radius)


def draw_text(text, font, color, x, y, align="left"):
    shadow = font.render(text, True, BLACK)
    img = font.render(text, True, color)
    rect = img.get_rect()
    if align == "center":
        rect.center = (x, y)
    elif align == "right":
        rect.topright = (x, y)
    else:
        rect.topleft = (x, y)
    screen.blit(shadow, (rect.x + 2, rect.y + 2))
    screen.blit(img, rect)


def draw_bar(x, y, width, height, value, max_value, color):
    pygame.draw.rect(screen, DARK_GRAY, (x, y, width, height), border_radius=4)
    fill = int(width * max(value, 0) / max_value)
    if fill > 0:
        pygame.draw.rect(screen, color, (x, y, fill, height), border_radius=4)
    pygame.draw.rect(screen, WHITE, (x, y, width, height), 2, border_radius=4)


def draw_ship(image, rect, flash):
    if flash > 0:
        bright = image.copy()
        bright.fill((90, 90, 90), special_flags=pygame.BLEND_RGB_ADD)
        screen.blit(bright, rect)
    else:
        screen.blit(image, rect)


def get_multiplier():
    return min(1 + streak // 5, 5)


def add_text(x, y, text, color, time=40):
    texts.append([x, y, text, time, color])


game_state = "menu"
score = 0
high_score = 0
new_high_score = False
health = 100
streak = 0
best_streak = 0
level = 1
kills = 0
boss = None
next_boss_score = 500
shoot_timer = 0
enemy_spawn_timer = 0
invincible_timer = 0
hit_flash = 0
banner_text = ""
banner_color = WHITE
banner_timer = 0

player = Player()
player_bullets = []
enemy_bullets = []
enemies = []
explosions = []
health_packs = []
texts = []


def reset_game():
    global score, health, streak, best_streak, level, kills, boss, next_boss_score
    global shoot_timer, enemy_spawn_timer, invincible_timer, hit_flash, banner_timer
    global player, new_high_score

    score = 0
    health = 100
    streak = 0
    best_streak = 0
    level = 1
    kills = 0
    boss = None
    next_boss_score = 500
    shoot_timer = 0
    enemy_spawn_timer = 0
    invincible_timer = 0
    hit_flash = 0
    banner_timer = 0
    new_high_score = False
    player = Player()
    player_bullets.clear()
    enemy_bullets.clear()
    enemies.clear()
    explosions.clear()
    health_packs.clear()
    texts.clear()


def spawn_enemy():
    roll = random.random()
    tank_chance = min(0.10 + level * 0.03, 0.30)
    fighter_chance = min(0.30 + level * 0.04, 0.45)
    if roll < tank_chance:
        kind = "tank"
    elif roll < tank_chance + fighter_chance:
        kind = "fighter"
    else:
        kind = "scout"
    enemies.append(Enemy(kind))


def fire_player_bullets():
    cx = player.rect.centerx
    top = player.rect.top

    shoot_sound.play()


    if streak >= 10:
        player_bullets.append(Bullet(cx - 14, top + 15, 0, -10, GREEN, "laser", 1))
        player_bullets.append(Bullet(cx + 14, top + 15, 0, -10, GREEN, "laser", 1))
    else:
        player_bullets.append(Bullet(cx, top, 0, -10, CYAN, "laser", 1))


def player_hit(damage):
    global health, streak, invincible_timer, hit_flash
    health -= damage
    streak = 0
    invincible_timer = 45
    hit_flash = 15

    plane_damage.play()

    explosions.append(Explosion(player.rect.centerx, player.rect.centery, 12))


def kill_enemy(enemy):
    global score, streak, best_streak, kills
    streak += 1


    enemy_down_sound.play() 


    if streak > best_streak:
        best_streak = streak
    kills += 1

    points = enemy.points * get_multiplier()
    score += points
    explosions.append(Explosion(enemy.rect.centerx, enemy.rect.centery, 25))
    add_text(enemy.rect.centerx, enemy.rect.centery, "+" + str(points), YELLOW)

    if random.random() < 0.12:
        health_packs.append(HealthPack(enemy.rect.centerx, enemy.rect.centery))

    if streak % 5 == 0:
        add_text(WIDTH // 2, 200, "STREAK " + str(streak) + "!", ORANGE, 60)


def kill_boss():
    global boss, score, level, health, streak, best_streak, kills
    global banner_text, banner_color, banner_timer

    streak += 1
    if streak > best_streak:
        best_streak = streak
    kills += 1

    bonus = 500 * level
    score += bonus
    for _ in range(8):
        x = boss.rect.centerx + random.randint(-70, 70)
        y = boss.rect.centery + random.randint(-40, 40)
        explosions.append(Explosion(x, y, 30))
    add_text(boss.rect.centerx, boss.rect.centery, "+" + str(bonus), YELLOW, 70)
    health_packs.append(HealthPack(boss.rect.centerx, boss.rect.centery))

    enemy_bullets.clear()
    boss = None
    level += 1
    health = min(100, health + 30)
    banner_text = "BOSS DEFEATED! LEVEL " + str(level)
    banner_color = GREEN
    banner_timer = 150


def update_stars():
    global planet_y, planet_x
    for star in stars:
        star[1] += star[2]
        if star[1] > HEIGHT:
            star[1] = 0
            star[0] = random.randint(0, WIDTH)
    planet_y += 0.25
    if planet_y > HEIGHT + 100:
        planet_y = -120
        planet_x = random.randint(50, WIDTH - 200)


def update_effects():
    for explosion in explosions[:]:
        explosion.update()
        if explosion.is_done():
            explosions.remove(explosion)

    for t in texts[:]:
        t[1] -= 1
        t[3] -= 1
        if t[3] <= 0:
            texts.remove(t)


def update_game():
    global shoot_timer, enemy_spawn_timer, invincible_timer, hit_flash, banner_timer
    global boss, next_boss_score, game_state, high_score, health
    global banner_text, banner_color, new_high_score

    keys = pygame.key.get_pressed()

    # Player movement and shooting
    player.move(keys)
    shoot_timer -= 1
    if keys[pygame.K_SPACE] and shoot_timer <= 0:
        shoot_timer = 12
        fire_player_bullets()

    # Enemy spawning
    enemy_spawn_timer += 1
    spawn_gap = max(25, 70 - level * 6)
    if boss is not None:
        spawn_gap = spawn_gap * 3
    if enemy_spawn_timer >= spawn_gap:
        enemy_spawn_timer = 0
        spawn_enemy()

    # Boss spawning
    if boss is None and score >= next_boss_score:
        boss = Boss()
        next_boss_score += 800
        banner_text = "WARNING! BOSS INCOMING"
        banner_color = RED
        banner_timer = 150

    # Player bullets
    for bullet in player_bullets[:]:
        bullet.update()
        if bullet.off_screen():
            player_bullets.remove(bullet)
            continue

        hit_something = False

        for enemy in enemies[:]:
            if bullet.rect.colliderect(enemy.rect):
                enemy.hp -= bullet.damage
                enemy.hit_timer = 5
                hit_something = True
                if enemy.hp <= 0:
                    kill_enemy(enemy)
                    enemies.remove(enemy)
                break

        if not hit_something and boss is not None and bullet.rect.colliderect(boss.rect):
            boss.hp -= bullet.damage
            boss.hit_timer = 4
            hit_something = True
            explosions.append(Explosion(bullet.rect.centerx, bullet.rect.top, 4))
            if boss.hp <= 0:
                kill_boss()

        if hit_something:
            player_bullets.remove(bullet)

    # Enemies
    for enemy in enemies[:]:
        enemy.update()
        if enemy.rect.top > HEIGHT:
            enemies.remove(enemy)
        elif invincible_timer == 0 and enemy.rect.colliderect(player.rect):
            player_hit(20)
            explosions.append(Explosion(enemy.rect.centerx, enemy.rect.centery, 25))
            enemies.remove(enemy)

    # Boss
    if boss is not None:
        boss.update()
        if invincible_timer == 0 and boss.rect.colliderect(player.rect):
            player_hit(25)

    # Enemy bullets
    for bullet in enemy_bullets[:]:
        bullet.update()
        if bullet.off_screen():
            enemy_bullets.remove(bullet)
        elif invincible_timer == 0 and bullet.rect.colliderect(player.rect):
            player_hit(bullet.damage)
            enemy_bullets.remove(bullet)

    # Health packs
    for pack in health_packs[:]:
        pack.update()
        if pack.rect.top > HEIGHT:
            health_packs.remove(pack)
        elif pack.rect.colliderect(player.rect):
            health = min(100, health + 20)
            health_pickup.play()
            add_text(player.rect.centerx, player.rect.top, "+20 HP", GREEN)
            health_packs.remove(pack)

    # Timers
    if invincible_timer > 0:
        invincible_timer -= 1
    if hit_flash > 0:
        hit_flash -= 1
    if banner_timer > 0:
        banner_timer -= 1

    update_effects()

    # End the run when the player is out of health
    if health <= 0:
        health = 0
        explosions.append(Explosion(player.rect.centerx, player.rect.centery, 70))
        if score > high_score:
            high_score = score
            new_high_score = True
        game_state = "game_over"


def draw_background():
    screen.blit(background, (0, 0))
    screen.blit(planet_image, (planet_x, int(planet_y)))
    for star in stars:
        brightness = 90 + star[2] * 55
        size = 2 if star[2] == 3 else 1
        pygame.draw.circle(screen, (brightness, brightness, brightness), (star[0], star[1]), size)


def draw_hud():
    draw_text("SCORE: " + str(score), font_medium, WHITE, 15, 10)
    draw_text("BEST: " + str(max(score, high_score)), font_small, YELLOW, 15, 45)

    draw_text("LEVEL " + str(level), font_medium, CYAN, WIDTH - 15, 10, "right")
    draw_text("KILLS: " + str(kills), font_small, WHITE, WIDTH - 15, 45, "right")

    draw_text("STREAK: " + str(streak), font_small, ORANGE, 15, 72)
    draw_text("SCORE x" + str(get_multiplier()), font_small, GREEN, 15, 94)
    if streak >= 10:
        draw_text("DOUBLE SHOT!", font_small, CYAN, 15, 116)

    if health > 60:
        bar_color = GREEN
    elif health > 30:
        bar_color = YELLOW
    else:
        bar_color = RED
    draw_text("HEALTH", font_small, WHITE, 15, HEIGHT - 60)
    draw_bar(15, HEIGHT - 35, 220, 22, health, 100, bar_color)
    draw_text(str(max(health, 0)), font_small, WHITE, 125, HEIGHT - 34, "center")

    if boss is not None:
        draw_bar(WIDTH // 2 - 180, 15, 360, 18, boss.hp, boss.max_hp, PINK)
        draw_text("BOSS", font_small, PINK, WIDTH // 2, 48, "center")


def draw_game():
    for pack in health_packs:
        pack.draw()
    for enemy in enemies:
        enemy.draw()
    if boss is not None:
        boss.draw()
    for bullet in player_bullets:
        bullet.draw()
    for bullet in enemy_bullets:
        bullet.draw()
    if health > 0:
        player.draw()
    for explosion in explosions:
        explosion.draw()
    for t in texts:
        draw_text(t[2], font_small, t[4], t[0], t[1], "center")

    if hit_flash > 0:
        red_layer = pygame.Surface((WIDTH, HEIGHT))
        red_layer.fill(RED)
        red_layer.set_alpha(hit_flash * 6)
        screen.blit(red_layer, (0, 0))

    draw_hud()

    if banner_timer > 0 and (banner_timer // 15) % 2 == 0:
        draw_text(banner_text, font_medium, banner_color, WIDTH // 2, 260, "center")


def draw_menu():
    draw_text("SPACEWORRIOR", font_title, CYAN, WIDTH // 2, 100, "center")
    draw_text("Defend the galaxy from the alien fleet!", font_small, WHITE, WIDTH // 2, 160, "center")

    if (pygame.time.get_ticks() // 500) % 2 == 0:
        draw_text("Press ENTER to Start", font_medium, YELLOW, WIDTH // 2, 225, "center")

    draw_text("Move: Arrow Keys / WASD     Shoot: SPACE     Pause: P     Quit: ESC",
              font_small, GRAY, WIDTH // 2, 285, "center")

    draw_text("ENEMIES", font_medium, ORANGE, WIDTH // 2, 335, "center")
    guide = [
        ("scout", "Scout", "1 HP - 10 pts", 0.9),
        ("fighter", "Fighter", "3 HP - 25 pts", 0.9),
        ("tank", "Tank", "6 HP - 50 pts", 0.8),
    ]
    x = 130
    for key, name, info, zoom in guide:
        small = pygame.transform.rotozoom(enemy_images[key], 0, zoom)
        screen.blit(small, small.get_rect(center=(x, 410)))
        draw_text(name, font_small, WHITE, x, 462, "center")
        draw_text(info, font_small, GRAY, x, 484, "center")
        x += 180
    small_boss = pygame.transform.rotozoom(boss_image, 0, 0.5)
    screen.blit(small_boss, small_boss.get_rect(center=(x, 410)))
    draw_text("BOSS", font_small, PINK, x, 462, "center")
    draw_text("Every 500+ pts", font_small, GRAY, x, 484, "center")

    draw_text("BEST SCORE: " + str(high_score), font_medium, YELLOW, WIDTH // 2, 550, "center")


def draw_overlay(alpha):
    layer = pygame.Surface((WIDTH, HEIGHT))
    layer.fill(BLACK)
    layer.set_alpha(alpha)
    screen.blit(layer, (0, 0))


def draw_game_over():
    global new_high_score
    draw_overlay(150)
    draw_text("GAME OVER", font_big, RED, WIDTH // 2, 150, "center")
    draw_text("Score: " + str(score), font_medium, WHITE, WIDTH // 2, 235, "center")
    if new_high_score:
        draw_text("NEW HIGH SCORE!", font_medium, YELLOW, WIDTH // 2, 275, "center")
    else:
        draw_text("Best Score: " + str(high_score), font_medium, YELLOW, WIDTH // 2, 275, "center")
    draw_text("Best Streak: " + str(best_streak), font_small, ORANGE, WIDTH // 2, 320, "center")
    draw_text("Level Reached: " + str(level), font_small, CYAN, WIDTH // 2, 348, "center")
    draw_text("Enemies Destroyed: " + str(kills), font_small, WHITE, WIDTH // 2, 376, "center")
    if (pygame.time.get_ticks() // 500) % 2 == 0:
        draw_text("Press ENTER to Play Again", font_medium, GREEN, WIDTH // 2, 450, "center")


def draw_paused():
    draw_overlay(130)
    draw_text("PAUSED", font_big, WHITE, WIDTH // 2, 260, "center")
    draw_text("Press P to continue", font_small, GRAY, WIDTH // 2, 320, "center")


# Main Game Loop
running = True
while running:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif event.key == pygame.K_RETURN and game_state in ("menu", "game_over"):
                reset_game()
                game_state = "playing"
            elif event.key == pygame.K_p and game_state == "playing":
                game_state = "paused"
            elif event.key == pygame.K_p and game_state == "paused":
                game_state = "playing"

    update_stars()

    if game_state == "playing":
        update_game()
    elif game_state == "game_over":
        update_effects()

    draw_background()

    if game_state == "menu":
        draw_menu()
    else:
        draw_game()
        if game_state == "paused":
            draw_paused()
        elif game_state == "game_over":
            draw_game_over()

    pygame.display.flip()
 
pygame.quit()

                