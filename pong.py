import random
import sys
import pygame

# Initialize Pygame
pygame.init()

# Screen Settings
WIDTH, HEIGHT = 800, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong")
clock = pygame.time.Clock()

# Colors & Fonts
BG_COLOR = (20, 20, 28)
WHITE = (240, 240, 240)
ACCENT = (59, 142, 208)
font = pygame.font.SysFont("consolas", 42, bold=True)

# Paddles & Ball Rectangles
PADDLE_W, PADDLE_H = 12, 90
BALL_SIZE = 14

left_paddle = pygame.Rect(30, HEIGHT // 2 - PADDLE_H // 2, PADDLE_W, PADDLE_H)
right_paddle = pygame.Rect(
    WIDTH - 30 - PADDLE_W, HEIGHT // 2 - PADDLE_H // 2, PADDLE_W, PADDLE_H
)
ball = pygame.Rect(
    WIDTH // 2 - BALL_SIZE // 2,
    HEIGHT // 2 - BALL_SIZE // 2,
    BALL_SIZE,
    BALL_SIZE,
)

# Speeds & Scores
PADDLE_SPEED = 6
ball_dx = 5 * random.choice((1, -1))
ball_dy = 5 * random.choice((1, -1))
left_score = 0
right_score = 0


def reset_ball():
  global ball_dx, ball_dy
  ball.center = (WIDTH // 2, HEIGHT // 2)
  ball_dx = 5 * random.choice((1, -1))
  ball_dy = 5 * random.choice((1, -1))


# Main Game Loop (Runs 60 times per second)
while True:
  # 1. Event Handling
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      pygame.quit()
      sys.exit()

  # 2. Paddle Movement (W/S and Up/Down Arrows)
  keys = pygame.key.get_pressed()
  if keys[pygame.K_w] and left_paddle.top > 0:
    left_paddle.y -= PADDLE_SPEED
  if keys[pygame.K_s] and left_paddle.bottom < HEIGHT:
    left_paddle.y += PADDLE_SPEED
  if keys[pygame.K_UP] and right_paddle.top > 0:
    right_paddle.y -= PADDLE_SPEED
  if keys[pygame.K_DOWN] and right_paddle.bottom < HEIGHT:
    right_paddle.y += PADDLE_SPEED

  # 3. Ball Movement & Wall Bounce
  ball.x += ball_dx
  ball.y += ball_dy

  if ball.top <= 0 or ball.bottom >= HEIGHT:
    ball_dy *= -1

  # 4. Paddle Collision & Speed Increase
  if ball.colliderect(left_paddle) and ball_dx < 0:
    ball_dx = -ball_dx * 1.05
  if ball.colliderect(right_paddle) and ball_dx > 0:
    ball_dx = -ball_dx * 1.05

  # 5. Scoring
  if ball.left <= 0:
    right_score += 1
    reset_ball()
  elif ball.right >= WIDTH:
    left_score += 1
    reset_ball()

  # 6. Drawing Everything on Screen
  screen.fill(BG_COLOR)
  pygame.draw.aaline(screen, (70, 70, 85), (WIDTH // 2, 0), (WIDTH // 2, HEIGHT))
  pygame.draw.rect(screen, WHITE, left_paddle, border_radius=6)
  pygame.draw.rect(screen, WHITE, right_paddle, border_radius=6)
  pygame.draw.ellipse(screen, ACCENT, ball)

  left_text = font.render(str(left_score), True, WHITE)
  right_text = font.render(str(right_score), True, WHITE)
  screen.blit(left_text, (WIDTH // 4, 25))
  screen.blit(right_text, (WIDTH * 3 // 4 - right_text.get_width(), 25))

  pygame.display.flip()
  clock.tick(60)
