import pygame
import random
import sys

pygame.init()

# ============================================================
# SETTINGS
# ============================================================

WIDTH = 1000
HEIGHT = 700
CELL = 40
FPS = 60

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Rising Water Maze")

clock = pygame.time.Clock()

# ============================================================
# COLORS
# ============================================================

BLACK = (12, 12, 18)
WHITE = (245, 245, 245)
GRAY = (90, 90, 100)
DARK_GRAY = (35, 35, 45)

BLUE = (40, 140, 255)
GREEN = (50, 220, 100)
RED = (235, 60, 60)
YELLOW = (255, 220, 40)
ORANGE = (255, 150, 40)

WATER_BLUE = (25, 105, 220)
WAVE_BLUE = (100, 190, 255)

# ============================================================
# FONTS
# ============================================================

font = pygame.font.SysFont("arial", 26)
small_font = pygame.font.SysFont("arial", 18)
big_font = pygame.font.SysFont("arial", 70)

try:
    title_font = pygame.font.Font(
        "Shrikhand-Regular.ttf",
        55
    )
except:
    title_font = pygame.font.SysFont(
        "arial",
        55,
        bold=True
    )

# ============================================================
# INTRODUCTION IMAGE
# ============================================================

try:
    intro_image = pygame.image.load(
        "mazeintro.jpg"
    ).convert()

    intro_image = pygame.transform.scale(
        intro_image,
        (WIDTH, HEIGHT)
    )

except pygame.error:
    print("ERROR: Could not load mazeintro.jpg")
    intro_image = None

# ============================================================
# ENEMY IMAGE
# ============================================================

try:
    enemy_image = pygame.image.load(
        "enemy.png"
    ).convert_alpha()

    enemy_image = pygame.transform.scale(
        enemy_image,
        (32, 32)
    )

except pygame.error:
    print("ERROR: Could not load enemy.png")
    enemy_image = None

# ============================================================
# KEY IMAGE
# ============================================================

try:
    key_image = pygame.image.load(
        "key.png"
    ).convert_alpha()

    key_image = pygame.transform.scale(
        key_image,
        (30, 30)
    )

except pygame.error:
    print("ERROR: Could not load key.png")
    key_image = None

# ============================================================
# MAP IMAGE
# ============================================================

try:
    map_image = pygame.image.load(
        "map.png"
    ).convert_alpha()

    map_image = pygame.transform.scale(
        map_image,
        (30, 30)
    )

except pygame.error:
    print("ERROR: Could not load map.png")
    map_image = None

# ============================================================
# 3 GUARANTEED-SOLVABLE MAPS
# ============================================================

maps = [

    # ========================================================
    # MAP 1
    # ========================================================

    [
        "###########E###########",
        "#     #               #",
        "# ### # ##### # ##### #",
        "#     # #           # #",
        "# # ### # ###### ## # #",
        "# #     #           # #",
        "# ##### ####### # ### #",
        "#       #       #     #",
        "### ### # ##### #######",
        "#       # #       #   #",
        "# ##### # # ##### # # #",
        "# #     # #     # # # #",
        "#   ##### ##### # # # #",
        "#K               #    #",
        "###########P###########"
    ],

    # ========================================================
    # MAP 2
    # ========================================================

    [
        "###########E###########",
        "#                     #",
        "####### # # #### #### #",
        "#       # #         # #",
        "# ##### # ######### # #",
        "# #     #         # # #",
        "# # ###### #### #   # #",
        "# #           # #     #",
        "# ##### ##### # #######",
        "#           # #       #",
        "##### ##### # ####### #",
        "#           #       # #",
        "# #### #### ####### # #",
        "#K                    #",
        "###########P###########"
    ],

    # ========================================================
    # MAP 3
    # ========================================================

    [
        "###########E###########",
        "#         #           #",
        "# ####### # ##### ### #",
        "#       # #         # #",
        "####### # ### ##### # #",
        "#       #         # # #",
        "# ##### ### ##### # # #",
        "# #   #             # #",
        "# # # ### ####### ### #",
        "# #         #         #",
        "# # ####### ######### #",
        "# #       #           #",
        "# ### ### ##### # ####",
        "#K                    #",
        "###########P###########"
    ]
]

TOTAL_MAPS = 3

# ============================================================
# KEY ROUTES
# ============================================================

key_routes = [

    # MAP 1
    [
        (1, 13),
        (5, 13),
        (5, 11)
    ],

    # MAP 2
    [
        (1, 13),
        (5, 13),
        (5, 11)
    ],

    # MAP 3
    [
        (1, 13),
        (5, 13),
        (5, 11)
    ]
]

# ============================================================
# CURRENT MAP
# ============================================================

current_map = 0
maze = maps[current_map]

MAZE_WIDTH = len(maze[0])
MAZE_HEIGHT = len(maze)

# ============================================================
# PLAYER
# ============================================================

player = pygame.Vector2(0, 0)

PLAYER_SIZE = 24

PLAYER_SPEED = 3.0
SPRINT_SPEED = 5.0

stamina = 100
lives = 3

TOTAL_KEYS = 3
keys_collected = 0

# ============================================================
# WATER
# ============================================================

water_level = HEIGHT

# VERY FAST WATER
water_speed = 0.12
water_acceleration = 0.00008

# ============================================================
# GAME STATES
# ============================================================

game_state = "menu"
countdown_timer = 3.0

# ============================================================
# MAP OBJECTS
# ============================================================

player_start = None
exit_pos = None
key_positions = []

# ============================================================
# MAIN PATH POSITIONS
# ============================================================

safe_path_positions = set()

# ============================================================
# BUTTONS
# ============================================================

play_button = pygame.Rect(
    WIDTH // 2 - 120,
    HEIGHT // 2 + 20,
    240,
    70
)

try_again_button = pygame.Rect(
    WIDTH // 2 - 140,
    430,
    280,
    70
)

play_again_button = pygame.Rect(
    WIDTH // 2 - 140,
    420,
    280,
    70
)

# ============================================================
# LOAD MAP
# ============================================================

def load_map():

    global maze
    global MAZE_WIDTH
    global MAZE_HEIGHT
    global player_start
    global exit_pos
    global key_positions
    global player
    global safe_path_positions

    maze = maps[current_map]

    MAZE_WIDTH = len(maze[0])
    MAZE_HEIGHT = len(maze)

    player_start = None
    exit_pos = None
    key_positions = []

    safe_path_positions = set()

    # --------------------------------------------------------
    # Find player and exit
    # --------------------------------------------------------

    for y, row in enumerate(maze):

        for x, tile in enumerate(row):

            position = pygame.Vector2(
                x * CELL + CELL // 2,
                y * CELL + CELL // 2
            )

            if tile == "P":
                player_start = position

            elif tile == "E":
                exit_pos = position

    # --------------------------------------------------------
    # Add guaranteed key positions
    # --------------------------------------------------------

    for x, y in key_routes[current_map]:

        position = pygame.Vector2(
            x * CELL + CELL // 2,
            y * CELL + CELL // 2
        )

        key_positions.append(position)

        safe_path_positions.add((x, y))

    # --------------------------------------------------------
    # Add player and exit to safe path
    # --------------------------------------------------------

    if player_start is not None:

        safe_path_positions.add(
            (
                int(player_start.x // CELL),
                int(player_start.y // CELL)
            )
        )

    if exit_pos is not None:

        safe_path_positions.add(
            (
                int(exit_pos.x // CELL),
                int(exit_pos.y // CELL)
            )
        )

    player = pygame.Vector2(player_start)

    return player


# ============================================================
# ENEMY
# ============================================================

class Enemy:

    def __init__(self, x, y):

        self.pos = pygame.Vector2(
            x * CELL + CELL // 2,
            y * CELL + CELL // 2
        )

        self.speed = random.uniform(0.8, 1.2)

        self.direction = random.choice([
            pygame.Vector2(1, 0),
            pygame.Vector2(-1, 0),
            pygame.Vector2(0, 1),
            pygame.Vector2(0, -1)
        ])

        self.change_timer = random.randint(
            60,
            150
        )

    def update(self):

        self.change_timer -= 1

        if self.change_timer <= 0:

            self.direction = random.choice([
                pygame.Vector2(1, 0),
                pygame.Vector2(-1, 0),
                pygame.Vector2(0, 1),
                pygame.Vector2(0, -1)
            ])

            self.change_timer = random.randint(
                60,
                150
            )

        new_pos = (
            self.pos
            + self.direction * self.speed
        )

        if not is_wall(new_pos):

            self.pos = new_pos

        else:

            self.direction *= -1

    def draw(self):

        if enemy_image is not None:

            enemy_rect = enemy_image.get_rect(
                center=(
                    int(self.pos.x),
                    int(self.pos.y)
                )
            )

            screen.blit(
                enemy_image,
                enemy_rect
            )

        else:

            pygame.draw.circle(
                screen,
                RED,
                (
                    int(self.pos.x),
                    int(self.pos.y)
                ),
                13
            )

            pygame.draw.circle(
                screen,
                WHITE,
                (
                    int(self.pos.x - 5),
                    int(self.pos.y - 3)
                ),
                3
            )

            pygame.draw.circle(
                screen,
                WHITE,
                (
                    int(self.pos.x + 5),
                    int(self.pos.y - 3)
                ),
                3
            )


# ============================================================
# CREATE ENEMIES
# ============================================================

def create_enemies():

    possible_positions = []

    for y in range(1, MAZE_HEIGHT - 1):

        for x in range(1, MAZE_WIDTH - 1):

            if maze[y][x] == " ":

                if (x, y) in safe_path_positions:
                    continue

                position = pygame.Vector2(
                    x * CELL + CELL // 2,
                    y * CELL + CELL // 2
                )

                if position.distance_to(
                    player_start
                ) > 180:

                    too_close_to_key = False

                    for key_pos in key_positions:

                        if position.distance_to(
                            key_pos
                        ) < 100:

                            too_close_to_key = True
                            break

                    if not too_close_to_key:

                        possible_positions.append(
                            (x, y)
                        )

    random.shuffle(possible_positions)

    enemies = []

    number_of_enemies = min(
        3 + current_map,
        len(possible_positions)
    )

    for i in range(number_of_enemies):

        x, y = possible_positions[i]

        enemies.append(
            Enemy(x, y)
        )

    return enemies


# ============================================================
# COLLISION
# ============================================================

def is_wall(pos):

    left = int(
        (pos.x - PLAYER_SIZE // 2)
        // CELL
    )

    right = int(
        (pos.x + PLAYER_SIZE // 2)
        // CELL
    )

    top = int(
        (pos.y - PLAYER_SIZE // 2)
        // CELL
    )

    bottom = int(
        (pos.y + PLAYER_SIZE // 2)
        // CELL
    )

    for y in range(
        top,
        bottom + 1
    ):

        for x in range(
            left,
            right + 1
        ):

            if x < 0 or x >= MAZE_WIDTH:
                return True

            if y < 0 or y >= MAZE_HEIGHT:
                return True

            if maze[y][x] == "#":
                return True

    return False


# ============================================================
# MOVE PLAYER
# ============================================================

def move_player(dx, dy):

    global player

    new_x = pygame.Vector2(
        player.x + dx,
        player.y
    )

    if not is_wall(new_x):

        player.x = new_x.x

    new_y = pygame.Vector2(
        player.x,
        player.y + dy
    )

    if not is_wall(new_y):

        player.y = new_y.y


# ============================================================
# RESET CURRENT MAP
# ============================================================

def reset_current_map():

    global player
    global water_level
    global water_speed
    global stamina
    global lives
    global keys_collected
    global enemies
    global countdown_timer

    player = pygame.Vector2(
        player_start
    )

    water_level = HEIGHT

    water_speed = 0.12

    stamina = 100

    lives = 3

    keys_collected = 0

    key_positions.clear()

    for x, y in key_routes[current_map]:

        key_positions.append(
            pygame.Vector2(
                x * CELL + CELL // 2,
                y * CELL + CELL // 2
            )
        )

    enemies = create_enemies()

    countdown_timer = 3.0


# ============================================================
# NEXT MAP
# ============================================================

def next_map():

    global current_map
    global game_state
    global player
    global water_level
    global water_speed
    global stamina
    global lives
    global keys_collected
    global countdown_timer

    current_map += 1

    if current_map >= TOTAL_MAPS:

        game_state = "final_win"

        return

    load_map()

    player = pygame.Vector2(
        player_start
    )

    water_level = HEIGHT

    water_speed = 0.12

    stamina = 100

    lives = 3

    keys_collected = 0

    countdown_timer = 3.0

    game_state = "countdown"

    reset_current_map()


# ============================================================
# DRAW MAZE
# ============================================================

def draw_maze():

    for y, row in enumerate(maze):

        for x, tile in enumerate(row):

            rect = pygame.Rect(
                x * CELL,
                y * CELL,
                CELL,
                CELL
            )

            if tile == "#":

                pygame.draw.rect(
                    screen,
                    DARK_GRAY,
                    rect
                )

                pygame.draw.rect(
                    screen,
                    GRAY,
                    rect,
                    1
                )

            else:

                pygame.draw.rect(
                    screen,
                    (45, 45, 55),
                    rect
                )


# ============================================================
# DRAW PLAYER
# ============================================================

def draw_player():

    pygame.draw.circle(
        screen,
        BLUE,
        (
            int(player.x),
            int(player.y)
        ),
        13
    )

    pygame.draw.circle(
        screen,
        WHITE,
        (
            int(player.x - 5),
            int(player.y - 3)
        ),
        3
    )

    pygame.draw.circle(
        screen,
        WHITE,
        (
            int(player.x + 5),
            int(player.y - 3)
        ),
        3
    )


# ============================================================
# DRAW KEYS
# ============================================================

def draw_keys():

    for key_pos in key_positions:

        if key_image is not None:

            key_rect = key_image.get_rect(
                center=(
                    int(key_pos.x),
                    int(key_pos.y)
                )
            )

            screen.blit(
                key_image,
                key_rect
            )

        else:

            pygame.draw.circle(
                screen,
                YELLOW,
                (
                    int(key_pos.x),
                    int(key_pos.y)
                ),
                9
            )

            pygame.draw.circle(
                screen,
                YELLOW,
                (
                    int(key_pos.x + 8),
                    int(key_pos.y)
                ),
                4
            )


# ============================================================
# DRAW EXIT
# ============================================================

def draw_exit():

    if keys_collected >= TOTAL_KEYS:

        color = GREEN

    else:

        color = RED

    rect = pygame.Rect(
        int(exit_pos.x - 14),
        int(exit_pos.y - 18),
        28,
        36
    )

    pygame.draw.rect(
        screen,
        color,
        rect
    )

    pygame.draw.circle(
        screen,
        YELLOW,
        (
            int(exit_pos.x + 6),
            int(exit_pos.y)
        ),
        3
    )


# ============================================================
# DRAW WATER
# ============================================================

def draw_water():

    if water_level >= HEIGHT:
        return

    water_rect = pygame.Rect(
        0,
        int(water_level),
        WIDTH,
        HEIGHT - int(water_level)
    )

    pygame.draw.rect(
        screen,
        WATER_BLUE,
        water_rect
    )

    for x in range(
        0,
        WIDTH,
        40
    ):

        pygame.draw.arc(
            screen,
            WAVE_BLUE,
            (
                x,
                int(water_level) - 6,
                40,
                12
            ),
            0,
            3.14,
            2
        )


# ============================================================
# DRAW HEART
# ============================================================

def draw_heart(
    x,
    y,
    size,
    filled=True
):

    if filled:

        color = RED

    else:

        color = DARK_GRAY

    pygame.draw.circle(
        screen,
        color,
        (
            int(x - size * 0.28),
            int(y - size * 0.15)
        ),
        int(size * 0.28)
    )

    pygame.draw.circle(
        screen,
        color,
        (
            int(x + size * 0.28),
            int(y - size * 0.15)
        ),
        int(size * 0.28)
    )

    points = [
        (
            int(x - size * 0.52),
            int(y - size * 0.05)
        ),
        (
            int(x + size * 0.52),
            int(y - size * 0.05)
        ),
        (
            int(x),
            int(y + size * 0.58)
        )
    ]

    pygame.draw.polygon(
        screen,
        color,
        points
    )


# ============================================================
# DRAW LIVES
# ============================================================

def draw_lives():

    start_x = 150

    for i in range(3):

        heart_x = start_x + i * 32
        heart_y = 22

        if i < lives:

            draw_heart(
                heart_x,
                heart_y,
                24,
                True
            )

        else:

            draw_heart(
                heart_x,
                heart_y,
                24,
                False
            )


# ============================================================
# DRAW SPRINT BUTTON
# ============================================================

sprint_button = pygame.Rect(
    760,
    8,
    110,
    30
)


def draw_sprint_button():

    pygame.draw.rect(
        screen,
        GREEN,
        sprint_button,
        border_radius=8
    )

    sprint_text = small_font.render(
        "SPRINT",
        True,
        BLACK
    )

    screen.blit(
        sprint_text,
        (
            sprint_button.centerx
            - sprint_text.get_width() // 2,
            sprint_button.centery
            - sprint_text.get_height() // 2
        )
    )


# ============================================================
# DRAW HUD
# ============================================================

def draw_hud():

    if map_image is not None:

        screen.blit(
            map_image,
            (10, 7)
        )

        map_text = font.render(
            f"{current_map + 1}/{TOTAL_MAPS}",
            True,
            WHITE
        )

        screen.blit(
            map_text,
            (45, 8)
        )

    else:

        map_text = font.render(
            f"MAP {current_map + 1}/{TOTAL_MAPS}",
            True,
            WHITE
        )

        screen.blit(
            map_text,
            (10, 10)
        )

    draw_lives()

    if key_image is not None:

        hud_key_image = pygame.transform.scale(
            key_image,
            (26, 26)
        )

        screen.blit(
            hud_key_image,
            (275, 8)
        )

    else:

        pygame.draw.circle(
            screen,
            YELLOW,
            (288, 21),
            8
        )

    key_counter = font.render(
        f"{keys_collected}/{TOTAL_KEYS}",
        True,
        (
            GREEN
            if keys_collected >= TOTAL_KEYS
            else WHITE
        )
    )

    screen.blit(
        key_counter,
        (310, 8)
    )

    draw_sprint_button()

    if water_level < 350:

        warning = font.render(
            "WATER RISING!",
            True,
            RED
        )

        screen.blit(
            warning,
            (600, 10)
        )


# ============================================================
# MENU
# ============================================================

def draw_menu():

    if intro_image is not None:

        screen.blit(
            intro_image,
            (0, 0)
        )

    else:

        screen.fill(BLACK)

    overlay = pygame.Surface(
        (WIDTH, HEIGHT),
        pygame.SRCALPHA
    )

    overlay.fill(
        (0, 0, 0, 100)
    )

    screen.blit(
        overlay,
        (0, 0)
    )

    # ========================================================
    # TITLE
    # ========================================================

    title = title_font.render(
        "RISING WATER MAZE",
        True,
        WHITE
    )

    screen.blit(
        title,
        (
            WIDTH // 2
            - title.get_width() // 2,
            HEIGHT // 2 - 90
        )
    )

    # ========================================================
    # PLAY BUTTON
    # ========================================================

    pygame.draw.rect(
        screen,
        GREEN,
        play_button,
        border_radius=12
    )

    play_text = font.render(
        "PLAY",
        True,
        BLACK
    )

    screen.blit(
        play_text,
        (
            play_button.centerx
            - play_text.get_width() // 2,
            play_button.centery
            - play_text.get_height() // 2
        )
    )


# ============================================================
# COUNTDOWN
# ============================================================

def draw_countdown():

    screen.fill(BLACK)

    draw_maze()
    draw_keys()
    draw_exit()
    draw_player()

    for enemy in enemies:

        enemy.draw()

    overlay = pygame.Surface(
        (WIDTH, HEIGHT),
        pygame.SRCALPHA
    )

    overlay.fill(
        (0, 0, 0, 160)
    )

    screen.blit(
        overlay,
        (0, 0)
    )

    if countdown_timer > 0:

        number = str(
            int(countdown_timer) + 1
        )

    else:

        number = "GO!"

    countdown_text = big_font.render(
        number,
        True,
        WHITE
    )

    screen.blit(
        countdown_text,
        (
            WIDTH // 2
            - countdown_text.get_width() // 2,
            HEIGHT // 2
            - countdown_text.get_height() // 2
        )
    )


# ============================================================
# MAP COMPLETE
# ============================================================

def draw_map_complete():

    screen.fill(BLACK)

    text = big_font.render(
        f"MAP {current_map + 1} COMPLETE!",
        True,
        GREEN
    )

    screen.blit(
        text,
        (
            WIDTH // 2
            - text.get_width() // 2,
            230
        )
    )

    if current_map + 1 < TOTAL_MAPS:

        next_text = font.render(
            f"Get ready for MAP {current_map + 2}",
            True,
            WHITE
        )

        screen.blit(
            next_text,
            (
                WIDTH // 2
                - next_text.get_width() // 2,
                340
            )
        )


# ============================================================
# FINAL WIN
# ============================================================

def draw_final_win():

    screen.fill(BLACK)

    # ========================================================
    # WINNING MESSAGE
    # ========================================================

    text = big_font.render(
        "YOU BEAT ALL 3 MAPS!",
        True,
        GREEN
    )

    screen.blit(
        text,
        (
            WIDTH // 2
            - text.get_width() // 2,
            200
        )
    )

    message = font.render(
        "You escaped the Rising Water Maze!",
        True,
        WHITE
    )

    screen.blit(
        message,
        (
            WIDTH // 2
            - message.get_width() // 2,
            310
        )
    )

    # ========================================================
    # PLAY AGAIN BUTTON
    # ========================================================

    pygame.draw.rect(
        screen,
        GREEN,
        play_again_button,
        border_radius=12
    )

    play_again_text = font.render(
        "PLAY AGAIN",
        True,
        BLACK
    )

    screen.blit(
        play_again_text,
        (
            play_again_button.centerx
            - play_again_text.get_width() // 2,
            play_again_button.centery
            - play_again_text.get_height() // 2
        )
    )


# ============================================================
# GAME OVER
# ============================================================

def draw_game_over():

    screen.fill(BLACK)

    text = big_font.render(
        "GAME OVER",
        True,
        RED
    )

    screen.blit(
        text,
        (
            WIDTH // 2
            - text.get_width() // 2,
            220
        )
    )

    message = font.render(
        "The water got you...",
        True,
        WHITE
    )

    screen.blit(
        message,
        (
            WIDTH // 2
            - message.get_width() // 2,
            330
        )
    )

    # ========================================================
    # TRY AGAIN BUTTON
    # ========================================================

    pygame.draw.rect(
        screen,
        GREEN,
        try_again_button,
        border_radius=12
    )

    try_again_text = font.render(
        "TRY AGAIN",
        True,
        BLACK
    )

    screen.blit(
        try_again_text,
        (
            try_again_button.centerx
            - try_again_text.get_width() // 2,
            try_again_button.centery
            - try_again_text.get_height() // 2
        )
    )


# ============================================================
# INITIALIZE FIRST MAP
# ============================================================

load_map()

player = pygame.Vector2(
    player_start
)

enemies = create_enemies()


# ============================================================
# MAIN GAME LOOP
# ============================================================

running = True

while running:

    dt = clock.tick(FPS) / 1000

    # ========================================================
    # EVENTS
    # ========================================================

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

        # ====================================================
        # HOME MENU
        # ====================================================

        if game_state == "menu":

            if event.type == pygame.MOUSEBUTTONDOWN:

                if play_button.collidepoint(
                    event.pos
                ):

                    current_map = 0

                    load_map()

                    reset_current_map()

                    game_state = "countdown"

        # ====================================================
        # GAME OVER
        # ====================================================

        if game_state == "game_over":

            if event.type == pygame.MOUSEBUTTONDOWN:

                if try_again_button.collidepoint(
                    event.pos
                ):

                    current_map = 0

                    load_map()

                    reset_current_map()

                    game_state = "countdown"

        # ====================================================
        # FINAL WIN
        # PLAY AGAIN RETURNS TO HOME SCREEN
        # ====================================================

        if game_state == "final_win":

            if event.type == pygame.MOUSEBUTTONDOWN:

                if play_again_button.collidepoint(
                    event.pos
                ):

                    current_map = 0

                    load_map()

                    reset_current_map()

                    game_state = "menu"

        # ====================================================
        # R KEY
        # ====================================================

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_r:

                current_map = 0

                load_map()

                reset_current_map()

                game_state = "menu"

    # ========================================================
    # COUNTDOWN
    # ========================================================

    if game_state == "countdown":

        countdown_timer -= dt

        draw_countdown()

        pygame.display.flip()

        if countdown_timer <= -0.8:

            game_state = "playing"

        continue

    # ========================================================
    # PLAYING
    # ========================================================

    if game_state == "playing":

        keys = pygame.key.get_pressed()

        dx = 0
        dy = 0

        if keys[pygame.K_w] or keys[pygame.K_UP]:
            dy -= 1

        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            dy += 1

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            dx -= 1

        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            dx += 1

        # ====================================================
        # NORMALIZE DIAGONAL MOVEMENT
        # ====================================================

        if dx != 0 or dy != 0:

            length = (
                dx ** 2
                + dy ** 2
            ) ** 0.5

            dx /= length
            dy /= length

        # ====================================================
        # SPRINT
        # ====================================================

        sprinting = (
            keys[pygame.K_LSHIFT]
            and stamina > 0
            and (dx != 0 or dy != 0)
        )

        if sprinting:

            speed = SPRINT_SPEED

            stamina -= 0.8

        else:

            speed = PLAYER_SPEED

            stamina += 0.4

        stamina = max(
            0,
            min(100, stamina)
        )

        move_player(
            dx * speed,
            dy * speed
        )

        # ====================================================
        # WATER
        # ====================================================

        water_level -= water_speed

        water_speed += water_acceleration

        # ====================================================
        # ENEMIES
        # ====================================================

        for enemy in enemies:

            enemy.update()

            if player.distance_to(
                enemy.pos
            ) < 25:

                lives -= 1

                player = pygame.Vector2(
                    player_start
                )

                if lives <= 0:

                    game_state = "game_over"

        # ====================================================
        # COLLECT KEYS
        # ====================================================

        for i in range(
            len(key_positions) - 1,
            -1,
            -1
        ):

            key_pos = key_positions[i]

            if player.distance_to(
                key_pos
            ) < 25:

                keys_collected += 1

                key_positions.pop(i)

        # ====================================================
        # EXIT
        # ====================================================

        if keys_collected >= TOTAL_KEYS:

            if player.distance_to(
                exit_pos
            ) < 30:

                if current_map + 1 >= TOTAL_MAPS:

                    game_state = "final_win"

                else:

                    game_state = "map_complete"

        # ====================================================
        # WATER COLLISION
        # ====================================================

        if (
            player.y
            + PLAYER_SIZE // 2
            >= water_level
        ):

            lives -= 1

            player = pygame.Vector2(
                player_start
            )

            water_level += 50

            if lives <= 0:

                game_state = "game_over"

        # ====================================================
        # DRAW GAME
        # ====================================================

        screen.fill(BLACK)

        draw_maze()

        draw_keys()

        draw_exit()

        for enemy in enemies:

            enemy.draw()

        draw_player()

        draw_water()

        draw_hud()

        pygame.display.flip()

    # ========================================================
    # MENU
    # ========================================================

    elif game_state == "menu":

        draw_menu()

        pygame.display.flip()

    # ========================================================
    # MAP COMPLETE
    # ========================================================

    elif game_state == "map_complete":

        draw_map_complete()

        pygame.display.flip()

        pygame.time.delay(1200)

        next_map()

    # ========================================================
    # FINAL WIN
    # ========================================================

    elif game_state == "final_win":

        draw_final_win()

        pygame.display.flip()

    # ========================================================
    # GAME OVER
    # ========================================================

    elif game_state == "game_over":

        draw_game_over()

        pygame.display.flip()


# ============================================================
# QUIT
# ============================================================

pygame.quit()
sys.exit()