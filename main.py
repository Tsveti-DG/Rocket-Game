import pygame
import sys
import random
from settings import *


pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('ROCKET GAME')
clock = pygame.time.Clock()


def check_for_quit_pause(high_score):
    game_paused = check_events(high_score, False)
    while game_paused:
        game_paused = check_events(high_score, game_paused)


def check_events(high_score, game_paused):
    for event in pygame.event.get():
        if event.type == pygame.KEYUP and event.key == pygame.K_SPACE:
            game_paused = not game_paused
        elif event.type == pygame.QUIT:
            write_score(high_score)
            quit_game()
    return game_paused


def quit_game():
    # write_score(high_score)
    pygame.quit()
    sys.exit()


def check_for_game_start():
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            return True
        elif event.type == pygame.QUIT:
            quit_game()
    return False


def write_score(high_score):
    with open(HIGH_SCORE_FILE_NAME, 'w') as f:
        f.write(str(high_score))


def read_score():
    high_score = 0
    if os.path.exists(HIGH_SCORE_FILE_NAME):
        with open(HIGH_SCORE_FILE_NAME, 'r') as f:
            try:
                high_score = int(f.read())
            except ValueError:
                pass
    return high_score


def set_counter(counter):
    if counter < FPS - 1:
        return counter + 1
    return 0


def generate_asteroid(image_numbers_list, coordinates_list):
    asteroid_img_num = random.randint(0, len(ASTEROID_IMAGES) - 1)
    image_numbers_list.append(asteroid_img_num)

    x = random.randint(
        0, WIDTH - ASTEROID_IMAGES[asteroid_img_num].get_width())
    y = random.randint(-HEIGHT, 0)
    coordinates_list.append([x, y])


def calculate_background_y(y, speed):
    next_y = y + speed
    if next_y < HEIGHT:
        return next_y
    return -HEIGHT


def calculate_star_coordinates(x, y, speed, image_width, y_position):
    next_y = y + speed
    if next_y < HEIGHT:
        return x, next_y

    return get_random_star_coords(image_width, y_position)


def get_random_star_coords(image_width, y_position):
    x = random.randint(0, WIDTH - image_width)
    return x, y_position


def calculate_rocket_x_move(x, keys_pressed):
    if (keys_pressed[pygame.K_LEFT] or keys_pressed[pygame.K_a]) and x > 0:
        return x - ROCKET_X_SPEED
    if (keys_pressed[pygame.K_RIGHT] or keys_pressed[pygame.K_d]) and x < WIDTH - ROCKET_WIDTH:
        return x + ROCKET_X_SPEED
    return x


def collision(point, x, y, width, height):
    return x <= point[0] < x + width and y <= point[1] < y + height


def check_for_asteroid_collision(point, coordinates_list, image_nums_list):
    for i, ast_coords in enumerate(coordinates_list):
        if collision(point, ast_coords[0], ast_coords[1], ASTEROID_IMAGES[image_nums_list[i]].get_width(), ASTEROID_IMAGES[image_nums_list[i]].get_height()):
            return True
    return False


def crashed_animation(bg_y1, bg_y2, game_over, rocket_rect):
    if game_over:
        for i in range(9):
            if i % 2 == 0:
                screen.blit(GAME_OVER_TEXT, GAME_OVER_RECT)
            else:
                screen.blit(GAME_OVER_TEXT_BLACK, GAME_OVER_RECT)

            screen.blit(CRASHED_ROCKET_IMAGE, rocket_rect)
            pygame.display.update(rocket_rect)
            pygame.display.update(GAME_OVER_RECT)
            pygame.time.delay(150)

        pygame.time.delay(800)
        draw_background(bg_y1, bg_y2)
        screen.blit(GAME_OVER_TEXT, GAME_OVER_RECT)
    else:
        screen.blit(CRASHED_ROCKET_IMAGE, rocket_rect)
        screen.blit(YOU_CRUSHED_TEXT, (WIDTH / 2 -
                    YOU_CRUSHED_TEXT.get_rect().width / 2, GAME_OVER_RECT.y))

    pygame.display.update()
    pygame.time.delay(1000)


def draw_background(y1, y2):
    screen.fill(BACKGROUND_COLOR)
    screen.blit(BG_IMAGE, (0, y1))
    screen.blit(BG_IMAGE, (0, y2))


def draw_scores(score, high_score):
    high_score_text = FONT.render(
        f'High score: {high_score}', True, TEXT_COLOR)
    screen.blit(high_score_text, (MARGIN, 0))
    score_text = FONT.render(f'Score: {score}', True, TEXT_COLOR)
    screen.blit(score_text, (SCORE_TEXT_X, 0))


def move_asteroids(asteroids_coordinates, speed):
    for coords in asteroids_coordinates:
        coords[1] += speed * ASTEROIDS_SPEED_INCREASE


def remove_asteroids_outside(indexes_to_remove, coordinates, image_numbers):
    for index in sorted(indexes_to_remove, reverse=True):
        coordinates.pop(index)
        image_numbers.pop(index)


def mainloop():
    lifes = MAX_LIFES
    score = 0
    high_score = read_score()
    asteroids_count = MIN_ASTEROIDS_COUNT
    speed = START_SPEED

    bg_image_y1 = -HEIGHT
    bg_image_y2 = 0
    rocket_x = WIDTH / 2 - ROCKET_WIDTH / 2
    star_x, star_y = WIDTH / 2 - STAR_SIZE / 2, 100
    star_hole_x, star_hole_y = 50, -100
    rocket_rect = pygame.Rect(rocket_x, ROCKET_Y, ROCKET_WIDTH, ROCKET_HEIGHT)

    counter = 0
    asteroids_image_numbers = []
    asteroids_coordinates = []

    visible = True
    time_invisible = 0
    untochable = False
    time_untouchable = 0

    game_started = False

    while True:
        draw_background(bg_image_y1, bg_image_y2)
        # draw_moving_elements(counter, star_x, star_y, asteroids_image_numbers, asteroids_coordinates, rocket_x, rocket_y, visible, star_hole_x, star_hole_y, immutable)

        # draw star
        img_num = counter // FRAME_RATE
        screen.blit(STAR_IMAGES[img_num // len(STAR_IMAGES)], (star_x, star_y))

        # draw asteroids
        for index, image_num in enumerate(asteroids_image_numbers):
            screen.blit(ASTEROID_IMAGES[image_num],
                        asteroids_coordinates[index])

        # draw rocket
        if visible and (not untochable or (untochable and counter // 2 % 2 == 0)):
            screen.blit(ROCKET_IMAGES[img_num], rocket_rect)

        # draw star hole
        screen.blit(STAR_HOLE_IMAGE, (star_hole_x + counter % 7, star_hole_y))

        # draw score and high score
        draw_scores(score, high_score)

        # draw speed
        speed_text = FONT.render(
            f'Speed: {int(speed * 10000)} km/h', True, TEXT_COLOR)
        screen.blit(speed_text, (SPEED_TEXT_X, SPEED_TEXT_Y))

        # draw lifes
        for i in range(lifes):
            screen.blit(LITTLE_ROCKET_IMAGE, (MARGIN + i *
                        (LITTLE_ROCKET_IMAGE.get_width() + MARGIN // 2), LIFES_Y))

        pygame.display.update()

        # check for start game
        while not game_started:
            game_started = check_for_game_start()

        check_for_quit_pause(high_score)

        # adding asteroids if needed
        if len(asteroids_coordinates) < asteroids_count:
            generate_asteroid(asteroids_image_numbers, asteroids_coordinates)

        # set frame counter
        counter = set_counter(counter)

        # move background images
        bg_image_y1 = calculate_background_y(bg_image_y1, speed)
        bg_image_y2 = calculate_background_y(bg_image_y2, speed)

        # move asteroids
        move_asteroids(asteroids_coordinates, speed)

        # find asteroids out of screen
        indexes_to_remove = [i for i, (_, y) in enumerate(
            asteroids_coordinates) if y >= HEIGHT]

        # removes asteroids if out of screen
        remove_asteroids_outside(
            indexes_to_remove, asteroids_coordinates, asteroids_image_numbers)

        # moving star
        star_x, star_y = calculate_star_coordinates(
            star_x, star_y, speed, STAR_SIZE, -STAR_SIZE)

        # check if collected star
        if collision(rocket_rect.center, star_x, star_y, STAR_SIZE, STAR_SIZE):
            star_x, star_y = get_random_star_coords(STAR_SIZE, -STAR_SIZE)
            score += 1
            if score > high_score:
                high_score = score
            # print(f'Score: {score}, Speed: {speed}')

        # move star hole
        star_hole_x, star_hole_y = calculate_star_coordinates(
            star_hole_x, star_hole_y, speed, STAR_HOLE_IMAGE.get_width(), STAR_HOLE_Y)

        # check collision with star hole
        # if entered in star hole rocket is invisible for a certain time
        if collision(rocket_rect.center, star_hole_x, star_hole_y, STAR_HOLE_IMAGE.get_width(), STAR_HOLE_IMAGE.get_height()):
            visible = False
            time_invisible = pygame.time.get_ticks()

        # checking if time invisible passed
        if not visible and pygame.time.get_ticks() - time_invisible > INVISIBLE_MILISECONDS:
            visible = True

        # checking collosion with asteroids
        # if collided with asteroid and has lifes, rocket is untouchable for a certain time
        crashed = check_for_asteroid_collision(
            rocket_rect.center, asteroids_coordinates, asteroids_image_numbers)
        if crashed and not untochable:
            lifes -= 1
            game_over = lifes <= 0
            crashed_animation(bg_image_y1, bg_image_y2, game_over, rocket_rect)
            if not game_over:
                untochable = True
                time_untouchable = pygame.time.get_ticks()
            else:
                score = 0
                lifes = MAX_LIFES
                write_score(high_score)
                mainloop()

        # checking if time untochable passed
        if untochable and pygame.time.get_ticks() - time_untouchable > UNTOUCHABLE_MILISECONDS:
            untochable = False

        # set speed and asteroids count
        speed = min(MAX_SPEED, START_SPEED + score *
                    SPEED_INCREASE / STEP_INCREASE)
        asteroids_count = min(MAX_ASTEROIDS_COUNT,
                              MIN_ASTEROIDS_COUNT + score // STEP_INCREASE)

        # move rocket left and right
        rocket_x = calculate_rocket_x_move(rocket_x, pygame.key.get_pressed())
        rocket_rect.x = rocket_x

        clock.tick(FPS)


if __name__ == '__main__':
    mainloop()
