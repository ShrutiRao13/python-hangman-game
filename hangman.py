import pygame
import math
import random
import time
import sys

pygame.init()

# ---------------- Window Setup ----------------
WIDTH, HEIGHT = 1300, 800
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("HANGMAN")
FPS = 60
clock = pygame.time.Clock()

# ---------------- Colors ----------------
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (220, 40, 40)
GREEN = (34, 177, 76)
BLUE = (30, 144, 255)
LIGHT_BLUE = (100, 200, 255)
YELLOW = (255, 230, 120)

# ---------------- Game Variables ----------------
radius = 24
space = 20
letters = []  # [x, y, letter, visible]
x_start = round((WIDTH - (radius*2 + space)*13)/2)
y_start = 600
A = 65  # ASCII for 'A'

# Create letter buttons (A-Z)
for i in range(26):
    x = x_start + space*2 + ((radius*2 + space)*(i % 13))
    y = y_start + ((i // 13)*(space + radius*2))
    letters.append([x, y, chr(A+i), True])

# Fonts
font = pygame.font.SysFont("comicsans", 45)
WORD_FONT = pygame.font.SysFont("comicsans", 20)
TITLE_FONT = pygame.font.SysFont("comicsans", 70)
CATEGORY_FONT = pygame.font.SysFont("comicsans", 50)
SMALL_FONT = pygame.font.SysFont("comicsans", 28)

# Load hangman images (make sure man0.png … man11.png exist)
images = [pygame.image.load(f"man{i}.png") for i in range(12)]

# Load bulb icon
bulb_icon = pygame.image.load("bulb.png")
bulb_icon = pygame.transform.scale(bulb_icon, (40, 40))

# Categories and words
categories = {
    "Cars": ["TESLA", "BMW", "MERCEDES", "AUDI", "FERRARI","VOLKSWAGEN","HYUNDAI","MUSTANG","ROLLSROYCE","HONDA","MARUTISUZUKI","CHEVROLET","TOYOTA","DODGE","FORD","JEEP","KIA","LEXUS","NISSAN","MAHINDRA","MASERATI","BENTLEY","JAGUAR","RENAULT","BUGATTI","LANDROVER","ASTONMARTIN"],
    "Places": ["QUEENSLAND","YUGOSLAVIA","ZAMBIA","XIAMEN","PHILIPPINES","ARGENTINA","OTTAWA","KUALA LUMPUR","BUENOS AIRES","PENNSYLVANIA","NEW YORK", "LONDON", "PARIS", "TOKYO", "SEOUL", "DUBAI", "SINGAPORE", "SYDNEY", "LOS ANGELES", "TORONTO", "ROME", "BERLIN", "AMSTERDAM", "BANGKOK", "MUMBAI", "DELHI", "BEIJING", "SHANGHAI", "MOSCOW", "ISTANBUL", "CAIRO", "RIO DE JANEIRO", "SAN FRANCISCO", "CHICAGO", "HONG KONG", "KUALA LUMPUR", "BARCELONA", "MADRID", "VENICE", "PRAGUE", "VIENNA", "CAPE TOWN", "ATHENS", "MEXICO CITY", "DUBLIN", "ZURICH", "EDINBURGH", "OSAKA", "KYOTO", "HANOI", "BALI", "DOHA", "ABU DHABI", "MANILA", "HELSINKI", "STOCKHOLM", "COPENHAGEN", "LISBON", "BUDAPEST", "WARSAW", "CHENNAI", "KOLKATA", "HYDERABAD", "JAIPUR", "PUNE", "AHMEDABAD", "GOA", "AGRA", "LUCKNOW", "VARANASI", "SHIMLA", "OOTY", "DARJEELING", "MALDIVES", "MAURITIUS", "BAKU", "OSLO", "REYKJAVIK", "HONOLULU", "SAN DIEGO", "VANCOUVER", "BOSTON", "WASHINGTON", "ATHENS", "CAIRO", "ISTANBUL", "MARRAKECH", "AMMAN", "TEHRAN", "KARACHI", "LAHORE", "COLOMBO", "KATHMANDU", "THIMPHU","INDIA","ICELAND"],
    "Music": ["DUSK TILL DAWN","LOVER","HEAT WAVES","ATTENTION","NIGHT CHANGES","WE DONT TALK ANYMORE","TREAT YOU BETTER","SHAPE OF YOU","HYMN FOR THE WEEKEND","BELIEVER","PERFECT","BESHARMI KI HEIGHT","GULAABI AAKHEIN","TINKU JIYA","TERA MUJHSE YE PEHLE KA NATA KOI","THE HUMMA SONG","DIL TO BACHHA HAI JI","ABHI NAA JAO CHHOD KAR","KALANK","STEAL MY GIRL","ANGEL BABY","DIL BHARA","KUN FAYA KUN","TUM TAK","HOTH RASILEY","SHEILA KI JAWANI","HAAYE OYE","LIKHE JO KHAT TUJHE","MERE SAMNEWALI KHIDKI MEIN","JADOO KI JHAPPI","CHEMTRAILS OVER THE COUNTRYCLUB","THATS WHAT MAKES YOU BEAUTIFUL","FEVICOL SE","KASHMIR MAIN TU KANYAKUMARI","BHEEGI BHEEGI RAATON MEIN","TAKI TAKI","SAKI SAKI","HAI ApNA DIL TO AAWARA","ISQ RISK","CHAAR KADAM","TERA HONE LAGA HU","CHAIYYA CHAIYYA","RAANJHANA","JUTTI MERI","SENORITA","KABIRA","TU MILEYA","TERE HAWALE","BAARISHEIN","CHALLA","HAWAYEIN","MAST MAGAN","CHUNNARI CHUNNARI","BULLEYA","BLUE EYES","UDI","PAARO","SAHIBA","NEELE NEELE AMBAR PAR","LAG JA GALE","FINDING HER","YE RAATEIN YE MAUSAM","ISHQ HAI","VE HAANIYAN","CHIKNI CHAMELI","IKTARA","DAGABAAZ RE"],
    "Hollywood Movies": ["INCEPTION", "AVENGERS", "INTERSTELLAR", "GLADIATOR", "TITANIC","AVATAR","DEAD POET SOCIETY","THE PURSUIT OF HAPPYNESS","HOME ALONE","BOSS BABY","THE SOUND OF MUSIC","JURASSIC PARK","MOANA","VENOW","DR STRANGER","BABYLON","GRAVES OF FIREFLIES","DEMON SLAYER","JUJUTSU KAISEN","SPIRITED AWAY","THE CONJURING","ANNABELLE","ROMEO AND JULIET","THRONE OF BLOOD","SCOTLAND","MACBETH","THE MERCHANT OF VENICE","AS YOU LIKE IT","CHARLIE CHAPLIN","CHARLIE AND THE CHOCOLATE FACTORY","THE MASK","DIE HARD","MR BEAN","THE EXORCIST","PSYCHO","MY NEIGHBOR TOTORO"],
    "Bollywood Movies" :["TUMBBAD","DANGAL","YES BOSS","AN EVENING IN PARIS","MUQADDAR KA SIKANDAR","JEWEL THIEF","HINDI MEDIUM","I AM KALAM","GUTHLEE LADOO","CHHICHHRE","HICHKI","MRS CHATTERJEE VS NORWAY","ENGLISH VINGLISH","LAGAAN","SWADES","ANGOOR","UDAAN","GURU","BHAAG MILKA BHAAG","CHAK DE INDIA","MARY KON","PAATHSHAALA","NIL BATTEY SANNATA","CHHALAANG","DON","TAARE ZAMEEN PAR","AWARA PAGAL DEEWANA","HERA PHERI","YEH JAWANI HAI DEEWANI","CHOKHER BALI","WAR","JAB WE MET","KOI MIL GYA","KAHAANI","RAID","DRISHYAM","JAANE BHI DO YAARO","MS DHONI","SHERSHAAH","THE LUNCHBOX"],
    "Codezilla":["CODE", "PROGRAM", "ALGORITHM", "DEBUG", "COMPILE", "EXECUTE", "VARIABLE", "FUNCTION", "OBJECT", "CLASS", "ARRAY", "STRING", "LOOP", "CONDITION", "SYNTAX", "LOGIC", "OPERATOR", "INPUT", "OUTPUT", "MODULE", "PACKAGE", "LIBRARY", "FRAMEWORK", "SOURCE CODE", "SCRIPT", "FILE", "COMMENT", "VERSION", "REPOSITORY", "TERMINAL", "CONSOLE", "OBJECT ORIENTED PROGRAMMING", "FUNCTIONAL PROGRAMMING", "STRUCTURED PROGRAMMING", "RECURSION", "INHERITANCE", "POLYMORPHISM", "ENCAPSULATION", "ABSTRACTION", "INTERFACE", "DATA STRUCTURE", "ALGORITHM DESIGN", "TIME COMPLEXITY", "SPACE COMPLEXITY", "STACK", "QUEUE", "LINKED LIST", "TREE", "GRAPH", "HASH TABLE", "DICTIONARY", "SET", "WRITE", "RUN", "TEST", "BUILD", "DEPLOY", "UPDATE", "INSTALL", "IMPORT", "EXPORT", "COMMIT", "PUSH", "PULL", "MERGE", "BUG", "ERROR","EXCEPTION","CRASH","FIX","TRACE","BREAKPOINT","HTML","CSS","JAVASCRIPT","REACT","NODE","API","DATABASE","SERVER","CLIENT","REQUEST","RESPONSE"]
}

# ---------------- Helper Functions ----------------
def reset_letters():
    for l in letters:
        l[3] = True

def use_hint(word, guessed):
    remaining = [ltr for ltr in set(word) if ltr not in guessed and ltr != " "]
    if remaining:
        return random.choice(remaining)
    return None

def draw_top_bar(category_name, score):
    top_text = f"Category: {category_name}    Score: {score}"
    top_font = pygame.font.SysFont("comicsans", 35)
    top_render = top_font.render(top_text, True, BLACK)
    win.blit(top_render, (400, 20))

# ---------------- Category Selection Screen (Main Menu) ----------------
def choose_category():
    run = True
    category_buttons = []
    button_width = 420
    button_height = 60
    start_x = (WIDTH - button_width) // 2
    start_y = 250
    gap = 20

    button_color = BLUE
    hover_color = LIGHT_BLUE
    text_color = WHITE

    for i, cat in enumerate(categories.keys()):
        rect = pygame.Rect(start_x, start_y + i*(button_height+gap), button_width, button_height)
        category_buttons.append((rect, cat))

    while run:
        win.fill(WHITE)

        # Title at top
        title_text = TITLE_FONT.render("HANGMAN", True, BLACK)
        win.blit(title_text, (WIDTH//2 - title_text.get_width()//2, 50))
        sub_text = SMALL_FONT.render("Guess the word before the man is hanged!", True, RED)
        win.blit(sub_text, (WIDTH//2 - sub_text.get_width()//2, 150))

        mouse_pos = pygame.mouse.get_pos()
        for rect, cat in category_buttons:
            color = hover_color if rect.collidepoint(mouse_pos) else button_color
            pygame.draw.rect(win, color, rect, border_radius=10)
            text = CATEGORY_FONT.render(cat, True, text_color)
            win.blit(text, (rect.x + rect.width//2 - text.get_width()//2,
                            rect.y + rect.height//2 - text.get_height()//2))

        pygame.display.update()
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                for rect, cat in category_buttons:
                    if rect.collidepoint(pos):
                        return cat

# ---------------- Draw Function ----------------
def draw(time_left, blink=False, bulb_glow=False):
    win.fill(WHITE)
    # Top bar
    draw_top_bar(category_name, score)
    # Bulb icon
    bulb_x = WIDTH - 75
    bulb_y = 20
    if bulb_glow:
        pygame.draw.circle(win, YELLOW, (bulb_x+20, bulb_y+20), 30)
    win.blit(bulb_icon, (bulb_x, bulb_y))
    # Timer
    if round_num > 1:
        timer_color = RED if blink else BLACK
        timer_font = pygame.font.SysFont("comicsans", 35)
        timer_text = timer_font.render(f"Time: {int(max(time_left,0))}s", True, timer_color)
        win.blit(timer_text, (WIDTH - 160, 70))
    # Word display
    # Prepare display_word with guessed letters
    display_word = ""
    for letter in current_word:
        if letter == " " or letter in guessed:
            display_word += letter + " "
        else:
            display_word += "_ "


    # Set max width and initial font
    max_width = WIDTH - 100
    font_size = 60
    word_font = pygame.font.SysFont("comicsans", font_size)

    # Reduce font if too wide
    while word_font.render(display_word, True, BLACK).get_width() > max_width and font_size > 20:
        font_size -= 2
        word_font = pygame.font.SysFont("comicsans", font_size)

    # Split into lines if still too long
    words = display_word.split(" ")
    lines = []
    current_line = ""
    for w in words:
        test_line = current_line + w + " "
        if word_font.render(test_line, True, BLACK).get_width() > max_width:
            lines.append(current_line.strip())
            current_line = w + " "
        else:
            current_line = test_line
    lines.append(current_line.strip())

    # Draw lines centered vertically
    start_y = HEIGHT//2 - (len(lines) * font_size)//2
    for i, line in enumerate(lines):
        text_surface = word_font.render(line, True, BLACK)
        win.blit(text_surface, (WIDTH//2 - text_surface.get_width()//2, start_y + i*font_size))

    # Hint text
    if hint_used and current_hint:
        hint_font = pygame.font.SysFont("comicsans", 30)
        hint_text = hint_font.render(f"Hint: {current_hint}", True, BLUE)
        win.blit(hint_text, (50, 110))
    # Letter buttons
    for x, y, ltr, visible in letters:
        if visible:
            pygame.draw.circle(win, BLACK, (x, y), radius, 4)
            ltr_text = font.render(ltr, True, BLACK)
            win.blit(ltr_text, (x - ltr_text.get_width()/2, y - ltr_text.get_height()/2))
    # Hangman image
    win.blit(images[hangman], (100, 150))
    pygame.display.update()

# ---------------- End Screen ----------------
def display_end_screen(message, color, word, score, delay=2000):
    win.fill(WHITE)
    draw_top_bar(category_name, score)
    message_font = pygame.font.SysFont("comicsans", 70)
    msg_text = message_font.render(message, True, color)
    msg_rect = msg_text.get_rect(center=(WIDTH//2, HEIGHT//2 - 80))
    win.blit(msg_text, msg_rect)
    # Word wrap
    display_word = word
    if len(display_word) > 12:
        if " " in display_word:
            parts = display_word.split(" ", 1)
            first_line, second_line = parts[0], parts[1]
        else:
            mid = len(display_word)//2
            first_line = display_word[:mid]
            second_line = display_word[mid:]
        word_font = pygame.font.SysFont("comicsans", 45)
        text1 = word_font.render(first_line, True, BLACK)
        text2 = word_font.render(second_line, True, BLACK)
        win.blit(text1, (WIDTH//2 - text1.get_width()//2, HEIGHT//2))
        win.blit(text2, (WIDTH//2 - text2.get_width()//2, HEIGHT//2 + 50))
    else:
        word_font = pygame.font.SysFont("comicsans", 50)
        text = word_font.render(display_word, True, BLACK)
        win.blit(text, (WIDTH//2 - text.get_width()//2, HEIGHT//2))
    # Score
    score_font = pygame.font.SysFont("comicsans", 45)
    score_text = score_font.render(f"Score: {score}", True, BLACK)
    win.blit(score_text, (WIDTH//2 - score_text.get_width()//2, HEIGHT//2 + 120))
    pygame.display.update()
    pygame.time.delay(delay)

# ---------------- Final Score Screen ----------------
def final_screen(final_score):
    while True:
        win.fill(WHITE)
        final_font = pygame.font.SysFont("comicsans", 80)
        final_text = final_font.render("GAME OVER", True, BLACK)
        win.blit(final_text, (WIDTH//2 - final_text.get_width()//2, 150))
        score_font = pygame.font.SysFont("comicsans", 60)
        score_text = score_font.render(f"FINAL SCORE: {final_score}", True, BLACK)
        win.blit(score_text, (WIDTH//2 - score_text.get_width()//2, 300))

        # Play Again & Quit
        btn_w, btn_h = 400, 80
        play_rect = pygame.Rect(WIDTH//2 - btn_w - 30, 550, btn_w, btn_h)
        quit_rect = pygame.Rect(WIDTH//2 + 30, 550, btn_w, btn_h)
        mouse_pos = pygame.mouse.get_pos()
        pygame.draw.rect(win, LIGHT_BLUE if play_rect.collidepoint(mouse_pos) else BLUE, play_rect, border_radius=10)
        pygame.draw.rect(win, LIGHT_BLUE if quit_rect.collidepoint(mouse_pos) else BLUE, quit_rect, border_radius=10)
        play_text = CATEGORY_FONT.render("Play Again", True, WHITE)
        quit_text = CATEGORY_FONT.render("Quit", True, WHITE)
        win.blit(play_text, (play_rect.x + play_rect.width//2 - play_text.get_width()//2,
                              play_rect.y + play_rect.height//2 - play_text.get_height()//2))
        win.blit(quit_text, (quit_rect.x + quit_rect.width//2 - quit_text.get_width()//2,
                              quit_rect.y + quit_rect.height//2 - quit_text.get_height()//2))

        pygame.display.update()
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                if play_rect.collidepoint(pos):
                    return True
                if quit_rect.collidepoint(pos):
                    return False

# ---------------- Main Game Loop ----------------
def run_game():
    global category_name, current_word, guessed, hangman, hint_used, current_hint, round_num, score, timer_start

    reset_letters()  
    category_name = choose_category()
    words_list = categories[category_name].copy()
    used_words = []

    def get_new_word():
        nonlocal words_list, used_words
        available_words = [w for w in words_list if w not in used_words]
        if not available_words:
            used_words.clear()
            available_words = words_list.copy()
        new_word = random.choice(available_words)
        used_words.append(new_word)
        return new_word

    current_word = get_new_word()
    guessed = []           
    hangman = 0
    hint_used = False
    current_hint = None
    round_num = 1
    score = 0
    round_time = 60
    timer_start = time.time()
    bulb_glow_until = 0.0


    globals()['current_word'] = current_word
    globals()['guessed'] = guessed
    globals()['hangman'] = hangman
    globals()['hint_used'] = hint_used
    globals()['current_hint'] = current_hint
    globals()['round_num'] = round_num
    globals()['score'] = score
    globals()['timer_start'] = timer_start

    while True:
        clock.tick(FPS)
        globals()['current_word'] = current_word
        globals()['guessed'] = guessed
        globals()['hangman'] = hangman
        globals()['hint_used'] = hint_used
        globals()['current_hint'] = current_hint
        globals()['round_num'] = round_num
        globals()['score'] = score

        # Timer
        elapsed = time.time() - timer_start
        time_left = round_time - elapsed
        blink = False
        if round_num > 1 and time_left <= 5:
            blink = int(time.time()*2) % 2 == 0
        if round_num > 1 and time_left <= 0:
            display_end_screen("TIME'S UP!", RED, current_word, score, delay=1000)
            round_num += 1
            if round_num > 5:
                break
            current_word = get_new_word()
            guessed = []
            hangman = 0
            reset_letters()
            hint_used = False
            current_hint = None
            timer_start = time.time()
            bulb_glow_until = 0.0
            continue

        bulb_glow = time.time() < bulb_glow_until
        draw(time_left, blink=blink, bulb_glow=bulb_glow)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                x_mouse, y_mouse = pygame.mouse.get_pos()
                bulb_x, bulb_y = WIDTH - 60, 20
                if bulb_x <= x_mouse <= bulb_x + 40 and bulb_y <= y_mouse <= bulb_y + 40 and not hint_used:
                    picked = use_hint(current_word, guessed)
                    if picked:
                        guessed.append(picked)
                        hint_used = True
                        score = max(0, score - 3)
                        current_hint = picked
                        bulb_glow_until = time.time() + 0.35
                for letter_btn in letters:
                    x, y, ltr, visible = letter_btn
                    if visible:
                        dist = math.sqrt((x - x_mouse)**2 + (y - y_mouse)**2)
                        if dist <= radius:
                            letter_btn[3] = False
                            guessed.append(ltr)
                            if ltr not in current_word:
                                hangman += 1

        # Check win
        won = all((ltr in guessed) or (ltr == " ") for ltr in current_word)
        if won:
            score += 10
            display_end_screen("YOU WON!", GREEN, current_word, score, delay=1000)
            round_num += 1
            if round_num > 5:
                break
            current_word = get_new_word()
            guessed = []
            hangman = 0
            reset_letters()
            hint_used = False
            current_hint = None
            timer_start = time.time()
            bulb_glow_until = 0.0
            continue

        # Check loss
        if hangman >= 11:
            display_end_screen("YOU LOST!", RED, current_word, score, delay=1500)
            round_num += 1
            if round_num > 5:
                break
            current_word = get_new_word()
            guessed = []
            hangman = 0
            reset_letters()
            hint_used = False
            current_hint = None
            timer_start = time.time()
            bulb_glow_until = 0.0
            continue

    return score

# ---------------- Main Program ----------------
while True:
    final_score = run_game()
    play_again = final_screen(final_score)
    if not play_again:
        break

pygame.quit()
sys.exit()
