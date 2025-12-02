import pygame, os


pygame.font.init()


def get_frame_images(image_string, images_count):
    images_dict = {}
    for i in range(images_count):
        images_dict[i] = pygame.image.load(os.path.join('images', f'{image_string}{i}.png'))
    return images_dict


WIDTH = 400
HEIGHT = 600
FPS = 60
ANIMATION_FRAMES = 4
FRAME_RATE = FPS // ANIMATION_FRAMES

MIN_ASTEROIDS_COUNT = 5
MAX_ASTEROIDS_COUNT = 8
MAX_LIFES = 3

ROCKET_X_SPEED = 4
START_SPEED = 3         # Dari - 2
MAX_SPEED = 5         # Dari - 2.5
SPEED_INCREASE = 0.1   # Dari - 0.1
ASTEROIDS_SPEED_INCREASE = 1.15
STEP_INCREASE = 1      # Dari - 5

UNTOUCHABLE_MILISECONDS = 2000
INVISIBLE_MILISECONDS = 1000

ROCKET_Y = 400
STAR_HOLE_Y = -1000
STAR_SIZE = 54

BACKGROUND_COLOR = (5, 1, 30)
TEXT_COLOR = (255, 255, 255)
SCORE_TEXT_X = 286
MARGIN = 7
LIFES_Y = 565
SPEED_TEXT_X, SPEED_TEXT_Y = 225, 570
HIGH_SCORE_FILE_NAME = 'high_score.txt'

IMAGES_FOLDER = 'images'
BG_IMAGE = pygame.transform.scale(pygame.image.load(os.path.join(IMAGES_FOLDER, 'starfield.png')), (WIDTH, HEIGHT))
# BG_IMAGE_0 = pygame.transform.scale(pygame.image.load(os.path.join(IMAGES_FOLDER, 'bg0.png')), (WIDTH, HEIGHT))
# BG_IMAGE_1 = pygame.transform.scale(pygame.image.load(os.path.join(IMAGES_FOLDER, 'bg1.png')), (WIDTH, HEIGHT))

STAR_IMAGE_0 = pygame.transform.scale(pygame.image.load(os.path.join(IMAGES_FOLDER, 's0.png')), (STAR_SIZE, STAR_SIZE))
STAR_IMAGE_1 = pygame.transform.scale(pygame.image.load(os.path.join(IMAGES_FOLDER, 's1.png')), (STAR_SIZE, STAR_SIZE))

STAR_IMAGES = {
    0: STAR_IMAGE_0,
    1: STAR_IMAGE_1,
}

ASTEROID_IMAGES = get_frame_images('a', 8)
ROCKET_IMAGES = get_frame_images('r', 4)

ROCKET_WIDTH = ROCKET_IMAGES[0].get_width()
ROCKET_HEIGHT = ROCKET_IMAGES[0].get_height()

CRASHED_ROCKET_IMAGE = pygame.image.load(os.path.join(IMAGES_FOLDER, 'r_crashed.png'))
LITTLE_ROCKET_IMAGE = pygame.transform.scale(ROCKET_IMAGES[0], (ROCKET_WIDTH * 0.5, ROCKET_HEIGHT * 0.5))
STAR_HOLE_IMAGE = pygame.transform.scale(pygame.image.load(os.path.join(IMAGES_FOLDER, 'star_hole.png')), (70, 40))

FONT = pygame.font.SysFont('Comic Sans MS', 18)
GAME_OVER_FONT = pygame.font.SysFont('Comic Sans MS', 32)
YOU_CRUSHED_TEXT = GAME_OVER_FONT.render(f'YOU CRASHED', True, TEXT_COLOR)
GAME_OVER_TEXT_BLACK = GAME_OVER_FONT.render(f'GAME OVER', True, ('black'))
GAME_OVER_TEXT = GAME_OVER_FONT.render(f'GAME OVER', True, TEXT_COLOR)
GAME_OVER_RECT = GAME_OVER_TEXT.get_rect()
GAME_OVER_RECT.x = WIDTH / 2 - GAME_OVER_RECT.width / 2
GAME_OVER_RECT.y = HEIGHT / 2 - GAME_OVER_RECT.height / 2
