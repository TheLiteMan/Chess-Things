import pygame

from settings import  WINDOW_WIDTH, WINDOW_HEIGHT
from menu import (
    MENU_BG, TITLE_COLOR,
    ACTIVE_BG, ACTIVE_BG_HOVER, ACTIVE_BORDER, ACTIVE_BORDER_HOVER, ACTIVE_TEXT,
    DISABLED_BG, DISABLED_BORDER, DISABLED_TEXT,
    update_particles, draw_particles,
)
from fonts import heavy, semibold
from locales import t

COLOR_CHOICES = ["w", "random", "b"]
DIFFICULTY_CHOICE = ["random", "greedy", "minimax"]
AVAILABLE_DIFFICULTIES = ("random", "greedy")

COLOR_RECTS = {
    "w": pygame.Rect(310, 240, 180, 60),
    "random": pygame.Rect(510, 240, 180, 60),
    "b": pygame.Rect(710, 240, 180, 60),
}

DIFFICULTY_RECTS = {
    "random": pygame.Rect(310, 400, 180, 60),
    "greedy": pygame.Rect(510, 400, 180, 60),
    "minimax": pygame.Rect(710, 400, 180, 60),
}

START_RECT = pygame.Rect(400, 540, 400, 70)
BACK_RECT = pygame.Rect(450, 700, 300, 55)

_fonts = None

def _get_fonts():
    global _fonts
    if _fonts is None:
        title_font = heavy(56)
        label_font = semibold(22)
        button_font = semibold(24)
        small_font = semibold(16)
        start_font = heavy(28)
        _fonts = (title_font, label_font, button_font, small_font, start_font)
    return _fonts

def _draw_choice_button(screen, rect, text, selected, hovered, button_font):
    if selected:
        bg = ACTIVE_BG
        border = ACTIVE_BORDER
        text_color = ACTIVE_TEXT
        border_width = 3
    elif hovered:
        bg = ACTIVE_BG_HOVER
        border = ACTIVE_BORDER_HOVER
        text_color = ACTIVE_TEXT
        border_width = 2
    else:
        bg = DISABLED_BG
        border = DISABLED_BORDER
        text_color = TITLE_COLOR
        border_width = 2

    pygame.draw.rect(screen, bg, rect, border_radius=10)
    pygame.draw.rect(screen, border, rect, border_width, border_radius=10)
    text_surf = button_font.render(text, True, text_color)
    text_rect = text_surf.get_rect(center=rect.center)
    screen.blit(text_surf, text_rect)

def _draw_disabled_button(screen, rect, text, soon_text, button_font, small_font):
    pygame.draw.rect(screen, DISABLED_BG, rect, border_radius=10)
    pygame.draw.rect(screen, DISABLED_BORDER, rect, 2, border_radius=10)
    main_surf = button_font.render(text, True, DISABLED_TEXT)
    main_rect = main_surf.get_rect(center=(rect.centerx, rect.centery - 8))
    screen.blit(main_surf, main_rect)
    soon_surf = small_font.render(soon_text, True, DISABLED_TEXT)
    soon_rect = soon_surf.get_rect(center=(rect.centerx, rect.centery + 16))
    screen.blit(soon_surf, soon_rect)

def draw_bot_setup(screen, settings, color_choice, difficulty_choice):
    lang = settings["ui_language"]

    screen.fill(MENU_BG)
    update_particles()
    draw_particles(screen)

    title_font, label_font, button_font, small_font, start_font = _get_fonts()

    title = title_font.render(t("bot_title", lang), True, TITLE_COLOR)
    title_rect = title.get_rect(center=(WINDOW_WIDTH // 2, 110))
    screen.blit(title, title_rect)

    color_label = label_font.render(t("bot_color_label", lang), True, TITLE_COLOR)
    screen.blit(color_label, (310, 200))

    diff_label = label_font.render(t("bot_difficulty_label", lang), True, TITLE_COLOR)
    screen.blit(diff_label, (310, 360))

    mouse_pos = pygame.mouse.get_pos()

    color_texts = {
        "w": t("bot_color_white", lang),
        "random": t("bot_color_random", lang),
        "b": t("bot_color_black", lang),
    }
    for key, rect in COLOR_RECTS.items():
        selected = (color_choice == key)
        hovered = rect.collidepoint(mouse_pos) and not selected
        _draw_choice_button(screen, rect, color_texts[key], selected, hovered, button_font)

    diff_texts = {
        "random": t("bot_diff_random", lang),
        "greedy": t("bot_diff_greedy", lang),
        "minimax": t("bot_diff_minimax", lang),
    }
    for key, rect in DIFFICULTY_RECTS.items():
        if key in AVAILABLE_DIFFICULTIES:
            selected = (difficulty_choice == key)
            hovered = rect.collidepoint(mouse_pos) and not selected
            _draw_choice_button(screen, rect, diff_texts[key], selected, hovered, button_font)
        else:
            _draw_disabled_button(screen, rect, diff_texts[key], t("bot_soon", lang), button_font, small_font)

    start_hovered = START_RECT.collidepoint(mouse_pos)
    start_bg = ACTIVE_BG_HOVER if start_hovered else ACTIVE_BG
    start_border = ACTIVE_BORDER_HOVER if start_hovered else ACTIVE_BORDER
    pygame.draw.rect(screen, start_bg, START_RECT, border_radius=12)
    pygame.draw.rect(screen, start_border, START_RECT, 3, border_radius=12)
    start_surf = start_font.render(t("bot_start", lang), True, ACTIVE_TEXT)
    start_text_rect =start_surf.get_rect(center=START_RECT.center)
    screen.blit(start_surf, start_text_rect)

    back_hovered = BACK_RECT.collidepoint(mouse_pos)
    back_bg = ACTIVE_BG_HOVER if back_hovered else ACTIVE_BG
    back_border = ACTIVE_BORDER_HOVER if back_hovered else ACTIVE_BORDER
    pygame.draw.rect(screen, back_bg, BACK_RECT, border_radius=12)
    pygame.draw.rect(screen, back_border, BACK_RECT, 3, border_radius=12)
    back_surf = button_font.render(t("bot_back", lang), True, ACTIVE_TEXT)
    back_text_rect = back_surf.get_rect(center=BACK_RECT.center)
    screen.blit(back_surf, back_text_rect)

def handle_bot_setup_click(mouse_pos, color_choice, difficulty_choice):
    for key, rect in COLOR_RECTS.items():
        if rect.collidepoint(mouse_pos):
            return None, key, difficulty_choice

    for key, rect in DIFFICULTY_RECTS.items():
        if key in AVAILABLE_DIFFICULTIES and rect.collidepoint(mouse_pos):
            return None, color_choice, key

    if START_RECT.collidepoint(mouse_pos):
        return "start", color_choice, difficulty_choice

    if BACK_RECT.collidepoint(mouse_pos):
        return "back", color_choice, difficulty_choice

    return None, color_choice, difficulty_choice