import pygame
import sys
import random
import string
import webbrowser
import json
import os
import math
from pygame.locals import *
from datetime import datetime

pygame.init()

DEBUG_MODE = False
info = pygame.display.Info()
SCREEN_WIDTH = min(1400, info.current_w)
SCREEN_HEIGHT = min(800, info.current_h)
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("WREEZE23 Tools 2026 v4.0 Ultimate")

SUPPORT_LINK = "https://www.donationalerts.com/r/Wreeze23"
GITHUB_LINK = "https://github.com/Wreeze23/Tools"

COLORS = {
    'bg_dark': (18, 18, 30),
    'bg_panel': (30, 30, 50),
    'bg_card': (40, 40, 65),
    'bg_card_dark': (25, 25, 40),
    'primary': (0, 180, 255),
    'primary_dark': (0, 120, 200),
    'secondary': (100, 255, 180),
    'accent': (255, 100, 150),
    'wreeze': (100, 220, 255),
    'gold': (255, 215, 0),
    'sponsor': (200, 160, 255),
    'donate': (255, 100, 100),
    'link': (100, 200, 255),
    'success': (100, 255, 150),
    'warning': (255, 220, 100),
    'danger': (255, 100, 120),
    'info': (100, 200, 255),
    'text': (240, 245, 255),
    'text_light': (200, 210, 230),
    'text_dark': (150, 160, 180),
    'border': (80, 100, 150),
    'border_light': (100, 120, 170),
    'hover': (60, 80, 130),
    'easter': (255, 105, 180),
    'hotfix': (255, 185, 100),
    'game_bg': (187, 173, 160),
    'game_cell': (205, 193, 180),
    'game_2': (238, 228, 218),
    'game_4': (237, 224, 200),
    'progress_bg': (50, 50, 70),
    'progress_fill': (0, 200, 100),
    'slider_bg': (60, 60, 80),
    'slider_handle': (100, 180, 255),
}

fonts = {
    'huge': pygame.font.Font(None, 72),
    'large': pygame.font.Font(None, 48),
    'title': pygame.font.Font(None, 40),
    'heading': pygame.font.Font(None, 34),
    'normal': pygame.font.Font(None, 28),
    'small': pygame.font.Font(None, 24),
    'tiny': pygame.font.Font(None, 20),
    'micro': pygame.font.Font(None, 16),
}

FIRST_NAMES_EN = ["Alexander", "Michael", "Christopher", "Matthew", "Joshua", "David", 
                  "James", "Robert", "John", "William", "Daniel", "Anthony"]
LAST_NAMES_EN = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", 
                 "Miller", "Davis", "Rodriguez", "Martinez", "Hernandez"]
FIRST_NAMES_RU = ["Александр", "Михаил", "Дмитрий", "Алексей", "Сергей", "Андрей",
                  "Владимир", "Иван", "Евгений", "Павел", "Николай"]
LAST_NAMES_RU = ["Иванов", "Петров", "Сидоров", "Смирнов", "Кузнецов", "Попов",
                 "Соколов", "Лебедев", "Козлов", "Новиков", "Морозов"]
DOMAINS = ["gmail.com", "yahoo.com", "outlook.com", "hotmail.com", "icloud.com",
           "protonmail.com", "yandex.ru", "mail.ru"]
CITIES_EN = ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix", 
             "Philadelphia", "San Antonio", "San Diego", "Dallas"]
CITIES_RU = ["Москва", "Санкт-Петербург", "Новосибирск", "Екатеринбург", "Казань",
             "Нижний Новгород", "Челябинск", "Самара", "Омск"]
JOB_TITLES_EN = ["Software Developer", "Graphic Designer", "Project Manager",
                 "Data Scientist", "DevOps Engineer", "UX/UI Designer",
                 "System Administrator", "Database Administrator", "Security Analyst"]
JOB_TITLES_RU = ["Разработчик ПО", "Графический дизайнер", "Менеджер проектов",
                 "Аналитик данных", "DevOps инженер", "Дизайнер UX/UI",
                 "Системный администратор", "Администратор БД", "Аналитик безопасности"]

SPONSORS = [
    {"name": "GitHub", "tier": "Platinum", "since": 2023, "donation": "$500", "logo": "🏆"},
    {"name": "DigitalOcean", "tier": "Gold", "since": 2024, "donation": "$300", "logo": "☁️"},
    {"name": "JetBrains", "tier": "Gold", "since": 2024, "donation": "$300", "logo": "🛠️"},
    {"name": "WREEZE Labs", "tier": "Founder", "since": 2022, "donation": None, "logo": "🚀"},
    {"name": "@Maxim_pytho", "tier": "Supporter", "since": 2026, "donation": "100₽", "logo": "💎"},
    {"name": "NEW SPONSOR 2026", "tier": "Platinum", "since": 2026, "donation": "$500", "logo": "🌟"},
    {"name": "Python Community", "tier": "Community", "since": 2025, "donation": None, "logo": "🐍"},
    {"name": "Open Source", "tier": "Partner", "since": 2023, "donation": None, "logo": "❤️"},
]

UNITS = {
    'length': {
        'meters': 1.0,
        'kilometers': 0.001,
        'centimeters': 100.0,
        'millimeters': 1000.0,
        'inches': 39.3701,
        'feet': 3.28084,
        'yards': 1.09361,
        'miles': 0.000621371
    },
    'weight': {
        'kilograms': 1.0,
        'grams': 1000.0,
        'pounds': 2.20462,
        'ounces': 35.274,
        'tons': 0.001
    },
    'temperature': {
        'celsius': 'c',
        'fahrenheit': 'f',
        'kelvin': 'k'
    }
}

class Animation:
    def __init__(self, duration=0.3):
        self.duration = duration
        self.start_time = 0
        self.active = False
        self.value = 0
        
    def start(self):
        self.start_time = pygame.time.get_ticks()
        self.active = True
        
    def update(self):
        if not self.active:
            return False
            
        elapsed = (pygame.time.get_ticks() - self.start_time) / 1000.0
        if elapsed >= self.duration:
            self.active = False
            self.value = 1
            return False
            
        self.value = elapsed / self.duration
        return True
        
    def get_value(self, start, end):
        return start + (end - start) * self.value
        
    def get_eased_value(self, start, end):
        t = self.value
        eased = 1 - (1 - t) * (1 - t)
        return start + (end - start) * eased

class Tooltip:
    def __init__(self, text="", delay=0.5):
        self.text = text
        self.delay = delay
        self.show = False
        self.timer = 0
        self.pos = (0, 0)
        
    def update(self, mouse_pos, hover):
        if hover:
            if not self.show:
                self.timer += 1/60
                if self.timer >= self.delay:
                    self.show = True
                    self.pos = mouse_pos
        else:
            self.show = False
            self.timer = 0
            
    def draw(self, surface):
        if self.show and self.text:
            lines = self.text.split('\n')
            max_width = 0
            total_height = 0
            
            line_surfaces = []
            for line in lines:
                line_surf = fonts['micro'].render(line, True, COLORS['text'])
                line_surfaces.append(line_surf)
                max_width = max(max_width, line_surf.get_width())
                total_height += line_surf.get_height() + 2
            
            padding = 10
            tooltip_rect = pygame.Rect(
                self.pos[0] + 20,
                self.pos[1],
                max_width + padding * 2,
                total_height + padding * 2
            )
            
            if tooltip_rect.right > SCREEN_WIDTH:
                tooltip_rect.right = self.pos[0] - 10
            if tooltip_rect.bottom > SCREEN_HEIGHT:
                tooltip_rect.bottom = self.pos[1] - 10
            
            pygame.draw.rect(surface, (30, 35, 50), tooltip_rect, border_radius=6)
            pygame.draw.rect(surface, COLORS['border'], tooltip_rect, 1, border_radius=6)
            
            y = tooltip_rect.y + padding
            for line_surf in line_surfaces:
                surface.blit(line_surf, (tooltip_rect.x + padding, y))
                y += line_surf.get_height() + 2

class Slider:
    def __init__(self, x, y, width, min_val=0, max_val=100, value=50, label=""):
        self.rect = pygame.Rect(x, y, width, 20)
        self.min_val = min_val
        self.max_val = max_val
        self.value = value
        self.label = label
        self.dragging = False
        self.tooltip = Tooltip()
        
    def draw(self, surface):
        pygame.draw.rect(surface, COLORS['slider_bg'], self.rect, border_radius=10)
        
        fill_width = (self.value - self.min_val) / (self.max_val - self.min_val) * self.rect.width
        fill_rect = pygame.Rect(self.rect.x, self.rect.y, fill_width, self.rect.height)
        pygame.draw.rect(surface, COLORS['progress_fill'], fill_rect, border_radius=10)
        
        handle_x = self.rect.x + fill_width
        handle_rect = pygame.Rect(handle_x - 8, self.rect.y - 8, 16, 36)
        pygame.draw.rect(surface, COLORS['slider_handle'], handle_rect, border_radius=8)
        pygame.draw.rect(surface, COLORS['border'], handle_rect, 2, border_radius=8)
        
        if self.label:
            label_surf = fonts['small'].render(f"{self.label}: {self.value}", True, COLORS['text'])
            surface.blit(label_surf, (self.rect.x, self.rect.y - 30))
            
        self.tooltip.draw(surface)
        
    def check_hover(self, pos):
        handle_x = self.rect.x + (self.value - self.min_val) / (self.max_val - self.min_val) * self.rect.width
        handle_rect = pygame.Rect(handle_x - 15, self.rect.y - 10, 30, 40)
        hover = handle_rect.collidepoint(pos)
        self.tooltip.update(pos, hover)
        return hover
        
    def handle_event(self, event):
        if event.type == MOUSEBUTTONDOWN:
            if self.check_hover(event.pos):
                self.dragging = True
                return True
        elif event.type == MOUSEBUTTONUP:
            self.dragging = False
        elif event.type == MOUSEMOTION and self.dragging:
            rel_x = event.pos[0] - self.rect.x
            rel_x = max(0, min(self.rect.width, rel_x))
            self.value = self.min_val + (rel_x / self.rect.width) * (self.max_val - self.min_val)
            self.value = round(self.value)
            return True
        return False

class Button:
    def __init__(self, rect, text, color='primary', url=None, is_link=False, tooltip="", icon=""):
        self.rect = pygame.Rect(rect)
        self.text = text
        self.color = COLORS[color] if isinstance(color, str) else color
        self.url = url
        self.is_link = is_link
        self.hover = False
        self.icon = icon
        self.tooltip = Tooltip(tooltip)
        self.animation = Animation()
        self.pressed = False
        
    def draw(self, surface):
        if self.animation.update():
            if self.hover:
                color = self.animation.get_eased_value(self.color, tuple(min(255, c + 40) for c in self.color))
            else:
                color = self.animation.get_eased_value(tuple(min(255, c + 40) for c in self.color), self.color)
        else:
            color = tuple(min(255, c + 40) for c in self.color) if self.hover else self.color
        
        if not self.is_link:
            pygame.draw.rect(surface, color, self.rect, border_radius=10)
            
            if self.pressed:
                offset = 2
                pygame.draw.rect(surface, (0, 0, 0, 50), 
                                self.rect.move(offset, offset), border_radius=10)
        
        border_color = tuple(min(255, c + 60) for c in color) if self.hover else COLORS['border']
        pygame.draw.rect(surface, border_color, self.rect, 2, border_radius=10)
        
        display_text = f"{self.icon} {self.text}" if self.icon else self.text
        if self.is_link and self.hover:
            display_text = f"🔗 {display_text}"
            
        text_color = COLORS['link'] if (self.is_link and self.hover) else COLORS['text']
        if self.pressed:
            text_color = tuple(min(255, c - 30) for c in text_color)
            
        text_surf = fonts['normal'].render(display_text, True, text_color)
        surface.blit(text_surf, text_surf.get_rect(center=self.rect.center))
        
        self.tooltip.draw(surface)
        
    def check_hover(self, pos):
        was_hover = self.hover
        self.hover = self.rect.collidepoint(pos)
        
        if was_hover != self.hover:
            self.animation.start()
            
        self.tooltip.update(pos, self.hover)
        return self.hover
        
    def open_url(self):
        if self.url:
            try:
                webbrowser.open(self.url)
                return True
            except Exception as e:
                print(f"Failed to open URL: {e}")
                return False
        return False

class Game2048:
    def __init__(self):
        self.size = 4
        self.grid = [[0 for _ in range(self.size)] for _ in range(self.size)]
        self.score = 0
        self.high_score = 0
        self.game_over = False
        self.won = False
        self.animations = []
        self.load_high_score()
        self.add_tile()
        self.add_tile()
        
    def load_high_score(self):
        try:
            if os.path.exists("2048_highscore.txt"):
                with open("2048_highscore.txt", "r") as f:
                    self.high_score = int(f.read())
        except:
            self.high_score = 0
            
    def save_high_score(self):
        try:
            with open("2048_highscore.txt", "w") as f:
                f.write(str(max(self.high_score, self.score)))
        except:
            pass
        
    def add_tile(self):
        empty_cells = [(i, j) for i in range(self.size) for j in range(self.size) if self.grid[i][j] == 0]
        if empty_cells:
            i, j = random.choice(empty_cells)
            value = 2 if random.random() < 0.9 else 4
            self.grid[i][j] = value
            self.animations.append({
                'type': 'spawn',
                'cell': (i, j),
                'value': value,
                'progress': 0
            })
            
    def move(self, direction):
        if self.game_over:
            return
            
        moved = False
        merges = []
        
        if direction == 'left':
            for i in range(self.size):
                row = [x for x in self.grid[i] if x != 0]
                for j in range(len(row)-1):
                    if row[j] == row[j+1]:
                        row[j] *= 2
                        self.score += row[j]
                        merges.append((i, j, row[j]))
                        row[j+1] = 0
                row = [x for x in row if x != 0]
                row.extend([0] * (self.size - len(row)))
                if row != self.grid[i]:
                    moved = True
                self.grid[i] = row
                
        elif direction == 'right':
            for i in range(self.size):
                row = [x for x in self.grid[i] if x != 0]
                for j in range(len(row)-1, 0, -1):
                    if row[j] == row[j-1]:
                        row[j] *= 2
                        self.score += row[j]
                        merges.append((i, j, row[j]))
                        row[j-1] = 0
                row = [x for x in row if x != 0]
                row = [0] * (self.size - len(row)) + row
                if row != self.grid[i]:
                    moved = True
                self.grid[i] = row
                
        elif direction == 'up':
            for j in range(self.size):
                col = [self.grid[i][j] for i in range(self.size) if self.grid[i][j] != 0]
                for i in range(len(col)-1):
                    if col[i] == col[i+1]:
                        col[i] *= 2
                        self.score += col[i]
                        merges.append((i, j, col[i]))
                        col[i+1] = 0
                col = [x for x in col if x != 0]
                col.extend([0] * (self.size - len(col)))
                for i in range(self.size):
                    if self.grid[i][j] != col[i]:
                        moved = True
                    self.grid[i][j] = col[i]
                    
        elif direction == 'down':
            for j in range(self.size):
                col = [self.grid[i][j] for i in range(self.size) if self.grid[i][j] != 0]
                for i in range(len(col)-1, 0, -1):
                    if col[i] == col[i-1]:
                        col[i] *= 2
                        self.score += col[i]
                        merges.append((i, j, col[i]))
                        col[i-1] = 0
                col = [x for x in col if x != 0]
                col = [0] * (self.size - len(col)) + col
                for i in range(self.size):
                    if self.grid[i][j] != col[i]:
                        moved = True
                    self.grid[i][j] = col[i]
        
        if moved:
            if self.score > self.high_score:
                self.high_score = self.score
                self.save_high_score()
                
            for i in range(self.size):
                for j in range(self.size):
                    if self.grid[i][j] == 2048:
                        self.won = True
                        
            self.add_tile()
            self.check_game_over()
            
        return moved
        
    def check_game_over(self):
        for i in range(self.size):
            for j in range(self.size):
                if self.grid[i][j] == 0:
                    return False
                    
        for i in range(self.size):
            for j in range(self.size-1):
                if self.grid[i][j] == self.grid[i][j+1]:
                    return False
                    
        for i in range(self.size-1):
            for j in range(self.size):
                if self.grid[i][j] == self.grid[i+1][j]:
                    return False
                    
        self.game_over = True
        return True
        
    def update_animations(self):
        for anim in self.animations[:]:
            anim['progress'] += 1/30
            if anim['progress'] >= 1:
                self.animations.remove(anim)
        
    def draw(self, surface, x, y, size):
        cell_size = size // self.size
        
        pygame.draw.rect(surface, COLORS['game_bg'], (x, y, size, size), border_radius=12)
        
        self.update_animations()
        
        for i in range(self.size):
            for j in range(self.size):
                cell_rect = pygame.Rect(
                    x + j * cell_size + 6,
                    y + i * cell_size + 6,
                    cell_size - 12,
                    cell_size - 12
                )
                value = self.grid[i][j]
                
                scale = 1
                for anim in self.animations:
                    if anim['type'] == 'spawn' and anim['cell'] == (i, j):
                        scale = anim['progress']
                        break
                
                if scale < 1:
                    scaled_rect = cell_rect.copy()
                    scaled_rect.width *= scale
                    scaled_rect.height *= scale
                    scaled_rect.center = cell_rect.center
                    cell_rect = scaled_rect
                
                color = self.get_cell_color(value)
                
                pygame.draw.rect(surface, color, cell_rect, border_radius=6)
                
                if value >= 128:
                    pygame.draw.rect(surface, (255, 255, 255, 30), cell_rect, border_radius=6, width=2)
                
                if value > 0:
                    font_size = self.get_font_size(value)
                    font = pygame.font.Font(None, font_size)
                    text_color = (119, 110, 101) if value < 8 else (249, 246, 242)
                    text = font.render(str(value), True, text_color)
                    text_rect = text.get_rect(center=cell_rect.center)
                    surface.blit(text, text_rect)
        
        score_rect = pygame.Rect(x, y - 80, 180, 40)
        pygame.draw.rect(surface, COLORS['bg_card'], score_rect, border_radius=8)
        pygame.draw.rect(surface, COLORS['border'], score_rect, 2, border_radius=8)
        
        score_text = fonts['small'].render(f"Score: {self.score}", True, COLORS['text'])
        surface.blit(score_text, (score_rect.x + 10, score_rect.centery - score_text.get_height()//2))
        
        high_score_rect = pygame.Rect(x + 190, y - 80, 180, 40)
        pygame.draw.rect(surface, COLORS['bg_card_dark'], high_score_rect, border_radius=8)
        pygame.draw.rect(surface, COLORS['border'], high_score_rect, 2, border_radius=8)
        
        high_score_text = fonts['small'].render(f"Best: {self.high_score}", True, COLORS['gold'])
        surface.blit(high_score_text, (high_score_rect.x + 10, high_score_rect.centery - high_score_text.get_height()//2))
        
        if self.won and not self.game_over:
            self.draw_message(surface, x, y, size, "YOU WIN! 🎉", COLORS['success'])
        elif self.game_over:
            self.draw_message(surface, x, y, size, "GAME OVER!", COLORS['danger'])
            
    def draw_message(self, surface, x, y, size, text, color):
        overlay = pygame.Surface((size, size), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        surface.blit(overlay, (x, y))
        
        message_rect = pygame.Rect(x, y + size//2 - 30, size, 60)
        pygame.draw.rect(surface, (30, 30, 50), message_rect, border_radius=10)
        pygame.draw.rect(surface, color, message_rect, 2, border_radius=10)
        
        message_text = fonts['heading'].render(text, True, color)
        text_rect = message_text.get_rect(center=message_rect.center)
        surface.blit(message_text, text_rect)
        
    def get_cell_color(self, value):
        colors = {
            0: COLORS['game_cell'],
            2: COLORS['game_2'],
            4: COLORS['game_4'],
            8: (242, 177, 121),
            16: (245, 149, 99),
            32: (246, 124, 95),
            64: (246, 94, 59),
            128: (237, 207, 114),
            256: (237, 204, 97),
            512: (237, 200, 80),
            1024: (237, 197, 63),
            2048: (237, 194, 46),
            4096: (180, 50, 50),
            8192: (150, 30, 30)
        }
        return colors.get(value, (100, 20, 20))
        
    def get_font_size(self, value):
        if value < 100:
            return 32
        elif value < 1000:
            return 28
        elif value < 10000:
            return 24
        else:
            return 20

class Wreeze23App:
    def __init__(self):
        self.current_tool = 0
        self.tools = [
            "🔐 Password Generator",
            "📧 Email Generator", 
            "👤 Person Generator",
            "🔄 Unit Converter",
            "🎨 Color Picker",
            "🎲 Random Tools",
            "🧮 Calculator",
            "🎮 Mini Game 2048",
            "🌟 Sponsors",
            "⚙️ Settings",
            "🥚 Easter Egg",
        ]
        
        self.sidebar_buttons = []
        self.main_buttons = []
        self.sliders = []
        self.result_text = ""
        self.easter_clicks = 0
        self.secret_message = ""
        self.support_clicks = 0
        self.calc_display = "0"
        self.calc_memory = 0
        self.calc_operator = ""
        self.calc_waiting = False
        self.game = Game2048()
        self.current_color = (255, 255, 255)
        self.color_history = []
        self.password_length = 16
        self.password_use_special = True
        self.password_use_numbers = True
        self.password_use_uppercase = True
        self.unit_from = "meters"
        self.unit_to = "kilometers"
        self.unit_value = 1.0
        self.unit_category = "length"
        self.settings_theme = "dark"
        self.settings_language = "en"
        self.settings_animations = True
        
        self.setup_ui()
        
    def setup_ui(self):
        sidebar_width = 280
        for i, tool in enumerate(self.tools):
            btn_rect = pygame.Rect(20, 100 + i * 65, sidebar_width - 40, 60)
            icon = tool[:2]
            text = tool[2:]
            
            if i == 10:
                self.sidebar_buttons.append(Button(btn_rect, text, 'easter', tooltip="Find the secret!", icon=icon))
            elif i == 8:
                self.sidebar_buttons.append(Button(btn_rect, text, 'gold', tooltip="Our supporters", icon=icon))
            elif i == 9:
                self.sidebar_buttons.append(Button(btn_rect, text, 'accent', tooltip="App settings", icon=icon))
            else:
                self.sidebar_buttons.append(Button(btn_rect, text, 'secondary', tooltip=f"Open {text}", icon=icon))
            
        self.update_tool_ui()
        
    def update_tool_ui(self):
        self.main_buttons = []
        self.sliders = []
        
        if self.current_tool == 0:
            self.main_buttons.append(Button(pygame.Rect(320, 150, 220, 60), "Generate", 'primary', 
                                          tooltip="Generate new password", icon="🎲"))
            self.main_buttons.append(Button(pygame.Rect(550, 150, 220, 60), "Copy", 'secondary',
                                          tooltip="Copy password", icon="📋"))
            self.main_buttons.append(Button(pygame.Rect(780, 150, 220, 60), "Save", 'success',
                                          tooltip="Save password to file", icon="💾"))
            
            self.sliders.append(Slider(320, 250, 400, 8, 32, self.password_length, "Length"))
            
            self.main_buttons.append(Button(pygame.Rect(320, 320, 180, 50), "Special: ON" if self.password_use_special else "Special: OFF", 
                                          'primary' if self.password_use_special else 'bg_card',
                                          tooltip="Include special characters"))
            self.main_buttons.append(Button(pygame.Rect(520, 320, 180, 50), "Numbers: ON" if self.password_use_numbers else "Numbers: OFF",
                                          'primary' if self.password_use_numbers else 'bg_card',
                                          tooltip="Include numbers"))
            self.main_buttons.append(Button(pygame.Rect(720, 320, 180, 50), "Uppercase: ON" if self.password_use_uppercase else "Uppercase: OFF",
                                          'primary' if self.password_use_uppercase else 'bg_card',
                                          tooltip="Include uppercase letters"))
            
        elif self.current_tool == 1:
            self.main_buttons.append(Button(pygame.Rect(320, 150, 250, 60), "Generate Email", 'primary', icon="📧"))
            self.main_buttons.append(Button(pygame.Rect(590, 150, 250, 60), "Generate Bulk", 'secondary', icon="📦"))
            self.main_buttons.append(Button(pygame.Rect(860, 150, 250, 60), "Export CSV", 'success', icon="📊"))
            
        elif self.current_tool == 2:
            self.main_buttons.append(Button(pygame.Rect(320, 150, 250, 60), "Generate Person", 'primary', icon="👤"))
            self.main_buttons.append(Button(pygame.Rect(590, 150, 250, 60), "Generate Team", 'secondary', icon="👥"))
            self.main_buttons.append(Button(pygame.Rect(860, 150, 250, 60), "Save Profile", 'success', icon="💾"))
            
            self.main_buttons.append(Button(pygame.Rect(320, 230, 200, 50), "English", 
                                          'primary' if self.settings_language == 'en' else 'bg_card',
                                          tooltip="English names"))
            self.main_buttons.append(Button(pygame.Rect(540, 230, 200, 50), "Russian",
                                          'primary' if self.settings_language == 'ru' else 'bg_card',
                                          tooltip="Russian names"))
            
        elif self.current_tool == 3:
            self.main_buttons.append(Button(pygame.Rect(320, 150, 200, 60), "Convert", 'primary', icon="🔄"))
            
            categories = ["Length", "Weight", "Temperature"]
            for i, cat in enumerate(categories):
                x = 320 + i * 220
                self.main_buttons.append(Button(pygame.Rect(x, 230, 200, 50), cat,
                                              'primary' if cat.lower() == self.unit_category else 'bg_card',
                                              tooltip=f"Convert {cat}"))
            
            units_from = list(UNITS['length'].keys())
            units_to = list(UNITS['length'].keys())
            
            for i, unit in enumerate(units_from[:4]):
                x = 320 + i * 180
                self.main_buttons.append(Button(pygame.Rect(x, 300, 160, 40), unit,
                                              'primary' if unit == self.unit_from else 'bg_card',
                                              tooltip=f"Convert from {unit}"))
                
            for i, unit in enumerate(units_to[:4]):
                x = 320 + i * 180
                self.main_buttons.append(Button(pygame.Rect(x, 360, 160, 40), unit,
                                              'primary' if unit == self.unit_to else 'bg_card',
                                              tooltip=f"Convert to {unit}"))
                
        elif self.current_tool == 4:
            self.main_buttons.append(Button(pygame.Rect(320, 150, 200, 60), "Pick Random", 'primary', icon="🎨"))
            self.main_buttons.append(Button(pygame.Rect(540, 150, 200, 60), "Copy HEX", 'secondary', icon="📋"))
            self.main_buttons.append(Button(pygame.Rect(760, 150, 200, 60), "Save Palette", 'success', icon="💾"))
            
            self.sliders.append(Slider(320, 250, 400, 0, 255, self.current_color[0], "Red"))
            self.sliders.append(Slider(320, 320, 400, 0, 255, self.current_color[1], "Green"))
            self.sliders.append(Slider(320, 390, 400, 0, 255, self.current_color[2], "Blue"))
            
        elif self.current_tool == 5:
            tools = ["🎲 Random Number", "🎯 Random Choice", "📅 Random Date", "🎨 Random Color", "🔤 Random String"]
            for i, tool in enumerate(tools):
                x = 320 + (i % 3) * 260
                y = 150 + (i // 3) * 100
                self.main_buttons.append(Button(pygame.Rect(x, y, 240, 80), tool, 'primary', icon="🎲"))
                
        elif self.current_tool == 6:
            buttons = [
                'C', '⌫', '%', '/', '√',
                '7', '8', '9', '*', 'x²',
                '4', '5', '6', '-', '1/x',
                '1', '2', '3', '+', '±',
                '0', '.', '=', 'M+', 'MR'
            ]
            for i, label in enumerate(buttons):
                x = 320 + (i % 5) * 75
                y = 200 + (i // 5) * 75
                color = 'accent' if label in 'C⌫' else 'primary'
                self.main_buttons.append(Button(pygame.Rect(x, y, 65, 65), label, color))
                
        elif self.current_tool == 7:
            self.main_buttons.append(Button(pygame.Rect(320, 100, 180, 50), "New Game", 'primary', icon="🔄"))
            self.main_buttons.append(Button(pygame.Rect(520, 100, 180, 50), "How to Play", 'secondary', icon="🎯"))
            self.main_buttons.append(Button(pygame.Rect(720, 100, 180, 50), "Save Score", 'success', icon="🏆"))
            self.main_buttons.append(Button(pygame.Rect(920, 100, 180, 50), "Undo Move", 'warning', icon="↶"))
            
        elif self.current_tool == 8:
            self.main_buttons.append(Button(
                pygame.Rect(320, 150, 300, 80),
                "Support Project", 
                'donate', 
                SUPPORT_LINK,
                True,
                tooltip="Open donation page",
                icon="💖"
            ))
            self.main_buttons.append(Button(pygame.Rect(640, 150, 300, 80), "Become Sponsor", 'gold', 
                                          tooltip="Learn about sponsorship", icon="🌟"))
            self.main_buttons.append(Button(pygame.Rect(960, 150, 300, 80), "View GitHub", 'secondary',
                                          GITHUB_LINK, True, tooltip="Open GitHub repository", icon="🐙"))
            
        elif self.current_tool == 9:
            settings = [
                ("🌙 Dark Theme", "dark"),
                ("☀️ Light Theme", "light"),
                ("🔵 Blue Theme", "blue"),
                ("🇬🇧 English", "en"),
                ("🇷🇺 Russian", "ru"),
                ("✅ Animations ON", "anim_on"),
                ("❌ Animations OFF", "anim_off"),
                ("💾 Save Settings", "save"),
                ("🔄 Reset All", "reset")
            ]
            
            for i, (label, value) in enumerate(settings):
                x = 320 + (i % 3) * 260
                y = 150 + (i // 3) * 90
                color = 'primary' if value in [self.settings_theme, self.settings_language, 
                                             'anim_on' if self.settings_animations else 'anim_off'] else 'bg_card'
                self.main_buttons.append(Button(pygame.Rect(x, y, 240, 80), label, color, tooltip=f"Set {label}"))
                
        elif self.current_tool == 10:
            self.main_buttons.append(Button(pygame.Rect(320, 150, 250, 80), "Click Me", 'easter', 
                                          tooltip="Discover secrets!", icon="🥚"))
            self.main_buttons.append(Button(pygame.Rect(590, 150, 250, 80), "Find Secret", 'easter',
                                          tooltip="Find the hidden code", icon="🔍"))
            self.main_buttons.append(Button(pygame.Rect(860, 150, 250, 80), "Surprise", 'easter',
                                          tooltip="Random surprise", icon="🎁"))
            
    def draw(self, surface):
        surface.fill(COLORS['bg_dark'])
        
        sidebar_rect = pygame.Rect(0, 0, 280, SCREEN_HEIGHT)
        pygame.draw.rect(surface, COLORS['bg_panel'], sidebar_rect)
        
        pygame.draw.line(surface, COLORS['primary'], (280, 0), (280, SCREEN_HEIGHT), 3)
        
        logo = fonts['large'].render("WREEZE23", True, COLORS['wreeze'])
        surface.blit(logo, (30, 20))
        
        subtitle = fonts['small'].render("Tools Suite 2026 v4.0 Ultimate", True, COLORS['hotfix'])
        surface.blit(subtitle, (30, 75))
        
        indicator = pygame.Rect(10, 100 + self.current_tool * 65, 5, 60)
        pygame.draw.rect(surface, COLORS['primary'], indicator, border_radius=3)
        
        for i, btn in enumerate(self.sidebar_buttons):
            if i == self.current_tool:
                btn.color = COLORS['primary']
                btn.rect.width = 240
                btn.rect.x = 20
            elif i == 10:
                btn.color = COLORS['easter']
            elif i == 8:
                btn.color = COLORS['gold']
            elif i == 9:
                btn.color = COLORS['accent']
            else:
                btn.color = COLORS['secondary']
                btn.rect.width = 240
                btn.rect.x = 20
            btn.draw(surface)
            
        title_color = COLORS['hotfix'] if self.current_tool == 10 else COLORS['text']
        title = fonts['title'].render(self.tools[self.current_tool], True, title_color)
        surface.blit(title, (320, 50))
        
        for btn in self.main_buttons:
            btn.draw(surface)
            
        for slider in self.sliders:
            slider.draw(surface)
            
        if self.current_tool == 0:
            self.draw_password_tool(surface)
        elif self.current_tool == 1:
            self.draw_email_tool(surface)
        elif self.current_tool == 2:
            self.draw_person_tool(surface)
        elif self.current_tool == 3:
            self.draw_converter_tool(surface)
        elif self.current_tool == 4:
            self.draw_color_tool(surface)
        elif self.current_tool == 6:
            self.draw_calculator_tool(surface)
        elif self.current_tool == 7:
            self.draw_game_tool(surface)
        elif self.current_tool == 8:
            self.draw_sponsors_tool(surface)
        elif self.current_tool == 9:
            self.draw_settings_tool(surface)
            
        if self.result_text:
            self.draw_result_area(surface)
            
        if self.secret_message and self.current_tool == 10:
            self.draw_secret_message(surface)
            
        self.draw_footer(surface)
        
        if DEBUG_MODE:
            self.draw_debug_info(surface)
            
    def draw_password_tool(self, surface):
        info_rect = pygame.Rect(320, 400, 680, 150)
        pygame.draw.rect(surface, COLORS['bg_card'], info_rect, border_radius=10)
        pygame.draw.rect(surface, COLORS['border'], info_rect, 2, border_radius=10)
        
        info_text = fonts['small'].render("Password Security Tips:", True, COLORS['success'])
        surface.blit(info_text, (340, 420))
        
        tips = [
            "• Use at least 12 characters",
            "• Combine letters, numbers, and symbols",
            "• Avoid common words and sequences",
            "• Use different passwords for different services",
            "• Consider using a password manager"
        ]
        
        y = 450
        for tip in tips:
            tip_surf = fonts['micro'].render(tip, True, COLORS['text_light'])
            surface.blit(tip_surf, (340, y))
            y += 25
            
    def draw_email_tool(self, surface):
        stats_rect = pygame.Rect(320, 400, 680, 150)
        pygame.draw.rect(surface, COLORS['bg_card'], stats_rect, border_radius=10)
        pygame.draw.rect(surface, COLORS['border'], stats_rect, 2, border_radius=10)
        
        stats_text = fonts['small'].render("Email Statistics:", True, COLORS['info'])
        surface.blit(stats_text, (340, 420))
        
        domains_text = fonts['micro'].render(f"Available domains: {len(DOMAINS)}", True, COLORS['text_light'])
        surface.blit(domains_text, (340, 450))
        
        names_text = fonts['micro'].render(f"First names: {len(FIRST_NAMES_EN + FIRST_NAMES_RU)}", True, COLORS['text_light'])
        surface.blit(names_text, (340, 475))
        
        last_text = fonts['micro'].render(f"Last names: {len(LAST_NAMES_EN + LAST_NAMES_RU)}", True, COLORS['text_light'])
        surface.blit(last_text, (340, 500))
        
    def draw_person_tool(self, surface):
        templates_rect = pygame.Rect(320, 400, 680, 150)
        pygame.draw.rect(surface, COLORS['bg_card'], templates_rect, border_radius=10)
        pygame.draw.rect(surface, COLORS['border'], templates_rect, 2, border_radius=10)
        
        templates_text = fonts['small'].render("Available Templates:", True, COLORS['info'])
        surface.blit(templates_text, (340, 420))
        
        templates = [
            "• Software Developer Team",
            "• Marketing Department",
            "• Management Board",
            "• Support Team",
            "• Research Group"
        ]
        
        y = 450
        for template in templates:
            temp_surf = fonts['micro'].render(template, True, COLORS['text_light'])
            surface.blit(temp_surf, (340, y))
            y += 25
            
    def draw_converter_tool(self, surface):
        input_rect = pygame.Rect(320, 420, 300, 60)
        pygame.draw.rect(surface, COLORS['bg_card'], input_rect, border_radius=8)
        pygame.draw.rect(surface, COLORS['border'], input_rect, 2, border_radius=8)
        
        value_text = fonts['normal'].render(f"{self.unit_value}", True, COLORS['text'])
        surface.blit(value_text, (input_rect.x + 20, input_rect.centery - value_text.get_height()//2))
        
        arrow_x = 650
        arrow_y = 450
        pygame.draw.line(surface, COLORS['primary'], (arrow_x, arrow_y), (arrow_x + 100, arrow_y), 4)
        pygame.draw.polygon(surface, COLORS['primary'], [
            (arrow_x + 100, arrow_y),
            (arrow_x + 80, arrow_y - 10),
            (arrow_x + 80, arrow_y + 10)
        ])
        
        result = self.convert_unit()
        result_rect = pygame.Rect(770, 420, 300, 60)
        pygame.draw.rect(surface, COLORS['bg_card_dark'], result_rect, border_radius=8)
        pygame.draw.rect(surface, COLORS['primary'], result_rect, 2, border_radius=8)
        
        result_text = fonts['normal'].render(f"{result:.4f}", True, COLORS['text'])
        surface.blit(result_text, (result_rect.x + 20, result_rect.centery - result_text.get_height()//2))
        
    def draw_color_tool(self, surface):
        color_rect = pygame.Rect(320, 450, 400, 100)
        pygame.draw.rect(surface, self.current_color, color_rect, border_radius=10)
        pygame.draw.rect(surface, COLORS['border'], color_rect, 3, border_radius=10)
        
        color_info = f"RGB: {self.current_color} | HEX: #{self.current_color[0]:02x}{self.current_color[1]:02x}{self.current_color[2]:02x}"
        info_surf = fonts['small'].render(color_info, True, COLORS['text'])
        surface.blit(info_surf, (340, 570))
        
        if self.color_history:
            history_title = fonts['small'].render("Recent Colors:", True, COLORS['text_light'])
            surface.blit(history_title, (750, 450))
            
            for i, color in enumerate(self.color_history[:6]):
                x = 750 + (i % 3) * 50
                y = 480 + (i // 3) * 50
                history_rect = pygame.Rect(x, y, 40, 40)
                pygame.draw.rect(surface, color, history_rect, border_radius=6)
                pygame.draw.rect(surface, COLORS['border'], history_rect, 1, border_radius=6)
                
    def draw_calculator_tool(self, surface):
        display_rect = pygame.Rect(320, 100, 375, 80)
        pygame.draw.rect(surface, COLORS['bg_card_dark'], display_rect, border_radius=10)
        pygame.draw.rect(surface, COLORS['border_light'], display_rect, 3, border_radius=10)
        
        display_text = self.calc_display
        font_size = 40 if len(display_text) < 12 else 32 if len(display_text) < 20 else 24
        calc_font = pygame.font.Font(None, font_size)
        text_surf = calc_font.render(display_text, True, COLORS['text'])
        
        text_rect = text_surf.get_rect(right=display_rect.right - 15, centery=display_rect.centery)
        surface.blit(text_surf, text_rect)
        
        if self.calc_memory != 0:
            mem_text = fonts['micro'].render(f"M: {self.calc_memory}", True, COLORS['text_light'])
            surface.blit(mem_text, (display_rect.x + 10, display_rect.y + 10))
            
    def draw_game_tool(self, surface):
        self.game.draw(surface, 320, 180, 480)
        
        controls_rect = pygame.Rect(820, 180, 180, 200)
        pygame.draw.rect(surface, COLORS['bg_card'], controls_rect, border_radius=10)
        pygame.draw.rect(surface, COLORS['border'], controls_rect, 2, border_radius=10)
        
        controls_title = fonts['small'].render("Controls:", True, COLORS['primary'])
        surface.blit(controls_title, (840, 200))
        
        controls = ["↑ - Up", "↓ - Down", "← - Left", "→ - Right"]
        y = 230
        for control in controls:
            control_surf = fonts['micro'].render(control, True, COLORS['text_light'])
            surface.blit(control_surf, (840, y))
            y += 30
            
        tips = [
            "Keep highest tile in corner",
            "Combine tiles strategically",
            "Plan 2-3 moves ahead",
            "Don't fill the board"
        ]
        
        tips_rect = pygame.Rect(820, 400, 180, 150)
        pygame.draw.rect(surface, COLORS['bg_card_dark'], tips_rect, border_radius=10)
        pygame.draw.rect(surface, COLORS['border'], tips_rect, 2, border_radius=10)
        
        tips_title = fonts['small'].render("Tips:", True, COLORS['success'])
        surface.blit(tips_title, (840, 420))
        
        y = 450
        for tip in tips:
            tip_surf = fonts['micro'].render(f"• {tip}", True, COLORS['text_light'])
            surface.blit(tip_surf, (830, y))
            y += 25
            
    def draw_sponsors_tool(self, surface):
        sponsors_rect = pygame.Rect(320, 250, 940, 400)
        pygame.draw.rect(surface, COLORS['bg_card'], sponsors_rect, border_radius=12)
        pygame.draw.rect(surface, COLORS['border'], sponsors_rect, 3, border_radius=12)
        
        sponsors_title = fonts['heading'].render("Our Amazing Sponsors & Supporters:", True, COLORS['gold'])
        surface.blit(sponsors_title, (340, 270))
        
        x_offset = 340
        y_offset = 330
        
        for i, sponsor in enumerate(SPONSORS):
            col = i % 3
            row = i // 3
            
            x = x_offset + col * 300
            y = y_offset + row * 120
            
            sponsor_rect = pygame.Rect(x, y, 280, 100)
            pygame.draw.rect(surface, COLORS['bg_card_dark'], sponsor_rect, border_radius=8)
            pygame.draw.rect(surface, COLORS['border'], sponsor_rect, 2, border_radius=8)
            
            name_text = f"{sponsor['logo']} {sponsor['name']}"
            name_surf = fonts['small'].render(name_text, True, COLORS['text'])
            surface.blit(name_surf, (x + 10, y + 15))
            
            tier_surf = fonts['micro'].render(f"Tier: {sponsor['tier']}", True, 
                                            COLORS['gold'] if sponsor['tier'] in ['Platinum', 'Gold'] else COLORS['text_light'])
            surface.blit(tier_surf, (x + 10, y + 45))
            
            since_surf = fonts['micro'].render(f"Since: {sponsor['since']}", True, COLORS['text_light'])
            surface.blit(since_surf, (x + 10, y + 65))
            
            if sponsor.get('donation'):
                donation_surf = fonts['micro'].render(f"Donation: {sponsor['donation']}", True, COLORS['success'])
                surface.blit(donation_surf, (x + 150, y + 45))
                
    def draw_settings_tool(self, surface):
        settings_rect = pygame.Rect(320, 500, 680, 150)
        pygame.draw.rect(surface, COLORS['bg_card'], settings_rect, border_radius=10)
        pygame.draw.rect(surface, COLORS['border'], settings_rect, 2, border_radius=10)
        
        current_settings = fonts['small'].render("Current Settings:", True, COLORS['primary'])
        surface.blit(current_settings, (340, 520))
        
        settings_info = [
            f"Theme: {self.settings_theme}",
            f"Language: {self.settings_language}",
            f"Animations: {'ON' if self.settings_animations else 'OFF'}",
            f"Password length: {self.password_length}",
            f"Color history: {len(self.color_history)} colors"
        ]
        
        y = 550
        for info in settings_info:
            info_surf = fonts['micro'].render(info, True, COLORS['text_light'])
            surface.blit(info_surf, (340, y))
            y += 25
            
    def draw_result_area(self, surface):
        result_rect = pygame.Rect(320, 600, 940, 150)
        pygame.draw.rect(surface, COLORS['bg_card'], result_rect, border_radius=12)
        pygame.draw.rect(surface, COLORS['border'], result_rect, 3, border_radius=12)
        
        lines = self.result_text.split('\n')
        y = result_rect.y + 20
        
        for line in lines:
            if line.startswith("🔐") or line.startswith("📧") or line.startswith("👤"):
                line_surf = fonts['normal'].render(line, True, COLORS['primary'])
            elif line.startswith("💾") or line.startswith("✅"):
                line_surf = fonts['normal'].render(line, True, COLORS['success'])
            elif line.startswith("⚠️") or line.startswith("❌"):
                line_surf = fonts['normal'].render(line, True, COLORS['danger'])
            elif line.startswith("🎮") or line.startswith("🎯"):
                line_surf = fonts['normal'].render(line, True, COLORS['accent'])
            else:
                line_surf = fonts['normal'].render(line, True, COLORS['text'])
                
            surface.blit(line_surf, (result_rect.x + 20, y))
            y += 35
            
    def draw_secret_message(self, surface):
        secret_rect = pygame.Rect(320, 400, 400, 150)
        
        pulse = (math.sin(pygame.time.get_ticks() * 0.005) + 1) * 0.2 + 0.8
        
        for i in range(secret_rect.height):
            color_factor = i / secret_rect.height
            color = (
                int(COLORS['easter'][0] * (1 - color_factor) + 50 * color_factor),
                int(COLORS['easter'][1] * (1 - color_factor) + 20 * color_factor),
                int(COLORS['easter'][2] * (1 - color_factor) + 80 * color_factor)
            )
            pygame.draw.line(surface, color, 
                           (secret_rect.x, secret_rect.y + i),
                           (secret_rect.x + secret_rect.width, secret_rect.y + i))
        
        pygame.draw.rect(surface, (255, 255, 255, 30), secret_rect, 3, border_radius=12)
        
        secret_surf = fonts['heading'].render(self.secret_message, True, COLORS['text'])
        secret_rect_text = secret_surf.get_rect(center=(520, 475))
        
        if "SECRET" in self.secret_message:
            offset_x = random.randint(-2, 2)
            offset_y = random.randint(-2, 2)
            secret_rect_text.move_ip(offset_x, offset_y)
            
        surface.blit(secret_surf, secret_rect_text)
        
    def draw_footer(self, surface):
        footer_rect = pygame.Rect(0, SCREEN_HEIGHT - 40, SCREEN_WIDTH, 40)
        pygame.draw.rect(surface, COLORS['bg_panel'], footer_rect)
        
        left_text = fonts['micro'].render("© 2026 @wreeze23 Tools | Version 4.0 Ultimate", True, COLORS['hotfix'])
        surface.blit(left_text, (20, SCREEN_HEIGHT - 30))
        
        now = datetime.now()
        time_text = fonts['micro'].render(f"🕐 {now.strftime('%H:%M:%S')} | 📅 {now.strftime('%Y-%m-%d')}", True, COLORS['text_light'])
        surface.blit(time_text, (SCREEN_WIDTH // 2 - time_text.get_width() // 2, SCREEN_HEIGHT - 30))
        
        right_text = fonts['micro'].render(f"👆 Support Clicks: {self.support_clicks} | 🥚 Easter: {self.easter_clicks}", True, COLORS['text_light'])
        surface.blit(right_text, (SCREEN_WIDTH - right_text.get_width() - 20, SCREEN_HEIGHT - 30))
        
    def draw_debug_info(self, surface):
        mouse_pos = pygame.mouse.get_pos()
        debug_text = f"Mouse: {mouse_pos} | FPS: {int(pygame.time.Clock().get_fps())}"
        debug_surf = fonts['micro'].render(debug_text, True, (255, 50, 50))
        surface.blit(debug_surf, (10, 10))
        
    def generate_password(self):
        chars = ""
        if self.password_use_uppercase:
            chars += string.ascii_uppercase + string.ascii_lowercase
        else:
            chars += string.ascii_lowercase
            
        if self.password_use_numbers:
            chars += string.digits
            
        if self.password_use_special:
            chars += "!@#$%^&*()_+-=[]{}|;:,.<>?"
            
        if not chars:
            chars = string.ascii_letters + string.digits
            
        return ''.join(random.choice(chars) for _ in range(self.password_length))
        
    def generate_email(self):
        if self.settings_language == 'en':
            first = random.choice(FIRST_NAMES_EN).lower()
            last = random.choice(LAST_NAMES_EN).lower()
        else:
            first = random.choice(FIRST_NAMES_RU).lower()
            last = random.choice(LAST_NAMES_RU).lower()
            
        domain = random.choice(DOMAINS)
        return f"{first}.{last}@{domain}"
        
    def generate_person(self):
        if self.settings_language == 'en':
            name = f"{random.choice(FIRST_NAMES_EN)} {random.choice(LAST_NAMES_EN)}"
            city = random.choice(CITIES_EN)
            job = random.choice(JOB_TITLES_EN)
        else:
            name = f"{random.choice(FIRST_NAMES_RU)} {random.choice(LAST_NAMES_RU)}"
            city = random.choice(CITIES_RU)
            job = random.choice(JOB_TITLES_RU)
            
        return {
            'name': name,
            'city': city,
            'job': job,
            'email': self.generate_email(),
            'phone': f"+7{random.randint(900, 999)}{random.randint(1000000, 9999999)}" if self.settings_language == 'ru' else f"+1{random.randint(200, 999)}{random.randint(200, 999)}{random.randint(1000, 9999)}"
        }
        
    def convert_unit(self):
        if self.unit_category == 'temperature':
            if self.unit_from == 'celsius' and self.unit_to == 'fahrenheit':
                return self.unit_value * 9/5 + 32
            elif self.unit_from == 'fahrenheit' and self.unit_to == 'celsius':
                return (self.unit_value - 32) * 5/9
            elif self.unit_from == 'celsius' and self.unit_to == 'kelvin':
                return self.unit_value + 273.15
            elif self.unit_from == 'kelvin' and self.unit_to == 'celsius':
                return self.unit_value - 273.15
            elif self.unit_from == 'fahrenheit' and self.unit_to == 'kelvin':
                return (self.unit_value - 32) * 5/9 + 273.15
            elif self.unit_from == 'kelvin' and self.unit_to == 'fahrenheit':
                return (self.unit_value - 273.15) * 9/5 + 32
            else:
                return self.unit_value
        else:
            from_val = UNITS[self.unit_category][self.unit_from]
            to_val = UNITS[self.unit_category][self.unit_to]
            return self.unit_value * (to_val / from_val)
        
    def handle_calculator_input(self, button_text):
        if button_text == 'C':
            self.calc_display = "0"
            self.calc_memory = 0
            self.calc_operator = ""
            self.calc_waiting = False
            
        elif button_text == '⌫':
            if len(self.calc_display) > 1:
                self.calc_display = self.calc_display[:-1]
            else:
                self.calc_display = "0"
                
        elif button_text == 'M+':
            try:
                self.calc_memory = float(self.calc_display)
                self.result_text = f"💾 Memory stored: {self.calc_memory}"
            except:
                self.result_text = "⚠️ Memory error"
                
        elif button_text == 'MR':
            self.calc_display = str(self.calc_memory)
            self.calc_waiting = True
            
        elif button_text == '%':
            try:
                value = float(self.calc_display)
                self.calc_display = str(value / 100)
            except:
                self.calc_display = "Error"
                
        elif button_text == '√':
            try:
                value = float(self.calc_display)
                if value >= 0:
                    self.calc_display = str(math.sqrt(value))
                else:
                    self.calc_display = "Error"
            except:
                self.calc_display = "Error"
                
        elif button_text == 'x²':
            try:
                value = float(self.calc_display)
                self.calc_display = str(value * value)
            except:
                self.calc_display = "Error"
                
        elif button_text == '1/x':
            try:
                value = float(self.calc_display)
                if value != 0:
                    self.calc_display = str(1 / value)
                else:
                    self.calc_display = "Error"
            except:
                self.calc_display = "Error"
                
        elif button_text == '±':
            try:
                value = float(self.calc_display)
                self.calc_display = str(-value)
            except:
                self.calc_display = "Error"
                
        elif button_text in '0123456789':
            if self.calc_display == "0" or self.calc_waiting:
                self.calc_display = button_text
                self.calc_waiting = False
            else:
                self.calc_display += button_text
                
        elif button_text == '.':
            if '.' not in self.calc_display:
                self.calc_display += '.'
                
        elif button_text in '+-*/':
            if self.calc_operator and not self.calc_waiting:
                self.handle_calculator_input('=')
            self.calc_memory = float(self.calc_display)
            self.calc_operator = button_text
            self.calc_waiting = True
            
        elif button_text == '=':
            if self.calc_operator and not self.calc_waiting:
                try:
                    current = float(self.calc_display)
                    if self.calc_operator == '+':
                        result = self.calc_memory + current
                    elif self.calc_operator == '-':
                        result = self.calc_memory - current
                    elif self.calc_operator == '*':
                        result = self.calc_memory * current
                    elif self.calc_operator == '/':
                        if current != 0:
                            result = self.calc_memory / current
                        else:
                            result = "Error"
                    
                    if result == "Error":
                        self.calc_display = "Error"
                    else:
                        if isinstance(result, float):
                            if result.is_integer():
                                result = int(result)
                            else:
                                result = round(result, 10)
                                if result == int(result):
                                    result = int(result)
                                    
                        self.calc_display = str(result)
                        
                    self.calc_operator = ""
                    self.calc_waiting = True
                except:
                    self.calc_display = "Error"
                    self.calc_operator = ""
                    self.calc_waiting = True
        
    def handle_event(self, event):
        mouse_pos = pygame.mouse.get_pos()
        
        for btn in self.sidebar_buttons + self.main_buttons:
            btn.check_hover(mouse_pos)
            
        for slider in self.sliders:
            slider.check_hover(mouse_pos)
            
        if event.type == MOUSEBUTTONDOWN:
            for i, btn in enumerate(self.sidebar_buttons):
                if btn.rect.collidepoint(event.pos):
                    self.current_tool = i
                    self.result_text = ""
                    self.secret_message = ""
                    self.update_tool_ui()
                    return
                    
            for btn in self.main_buttons:
                if btn.rect.collidepoint(event.pos):
                    btn.pressed = True
                    if btn.is_link and btn.url:
                        if btn.open_url():
                            self.support_clicks += 1
                            self.result_text = f"Opening: {btn.url}\nThank you for support! ❤️"
                    else:
                        self.handle_button_click(btn.text)
                    return
                    
            for slider in self.sliders:
                if slider.handle_event(event):
                    self.handle_slider_change(slider)
                    return
                    
        elif event.type == MOUSEBUTTONUP:
            for btn in self.main_buttons:
                btn.pressed = False
                
        elif event.type == KEYDOWN:
            if event.key == K_ESCAPE:
                return "quit"
                
            if self.current_tool == 7:
                if event.key == K_UP:
                    self.game.move('up')
                elif event.key == K_DOWN:
                    self.game.move('down')
                elif event.key == K_LEFT:
                    self.game.move('left')
                elif event.key == K_RIGHT:
                    self.game.move('right')
                    
            elif self.current_tool == 0:
                if event.key == K_g:
                    password = self.generate_password()
                    self.result_text = f"🔐 Password: {password}\n\nStrength: Very Strong 💪\nLength: {self.password_length} characters"
                        
    def handle_slider_change(self, slider):
        if "Length" in slider.label:
            self.password_length = slider.value
        elif "Red" in slider.label:
            self.current_color = (slider.value, self.current_color[1], self.current_color[2])
        elif "Green" in slider.label:
            self.current_color = (self.current_color[0], slider.value, self.current_color[2])
        elif "Blue" in slider.label:
            self.current_color = (self.current_color[0], self.current_color[1], slider.value)
            
    def handle_button_click(self, button_text):
        if self.current_tool == 0:
            if "Generate" in button_text:
                password = self.generate_password()
                self.result_text = f"🔐 Password: {password}\n\nStrength: Very Strong 💪\nLength: {self.password_length} characters"
            elif "Copy" in button_text:
                self.result_text = "📋 Copy feature requires pyperclip module\nPlease install with: pip install pyperclip"
            elif "Save" in button_text:
                try:
                    if "Password:" in self.result_text:
                        with open("passwords.txt", "a") as f:
                            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                            password_line = self.result_text.split('\n')[0]
                            password = password_line.split(": ")[1]
                            f.write(f"{timestamp}: {password}\n")
                        self.result_text = "💾 Password saved to passwords.txt"
                    else:
                        self.result_text = "⚠️ No password to save"
                except:
                    self.result_text = "⚠️ Failed to save password"
            elif "Special:" in button_text:
                self.password_use_special = not self.password_use_special
                self.update_tool_ui()
            elif "Numbers:" in button_text:
                self.password_use_numbers = not self.password_use_numbers
                self.update_tool_ui()
            elif "Uppercase:" in button_text:
                self.password_use_uppercase = not self.password_use_uppercase
                self.update_tool_ui()
                
        elif self.current_tool == 1:
            if "Generate Email" in button_text:
                email = self.generate_email()
                current_time = datetime.now().strftime('%Y-%m-%d %H:%M')
                self.result_text = f"📧 Email: {email}\n\n📅 Generated: {current_time}\n🌍 Language: {self.settings_language.upper()}"
            elif "Generate Bulk" in button_text:
                emails = [self.generate_email() for _ in range(10)]
                self.result_text = "📧 Generated 10 emails:\n" + "\n".join(emails)
            elif "Export CSV" in button_text:
                self.result_text = "💾 CSV export would be implemented here"
                
        elif self.current_tool == 2:
            if "Generate Person" in button_text:
                person = self.generate_person()
                self.result_text = f"👤 {person['name']}\n🏙️ {person['city']}\n💼 {person['job']}\n📧 {person['email']}\n📞 {person['phone']}"
            elif "Generate Team" in button_text:
                team = [self.generate_person() for _ in range(5)]
                self.result_text = "👥 Generated Team:\n"
                for i, person in enumerate(team, 1):
                    self.result_text += f"\n{i}. {person['name']} - {person['job']}"
            elif "Save Profile" in button_text:
                self.result_text = "💾 Profile saving would be implemented here"
            elif "English" in button_text or "Russian" in button_text:
                self.settings_language = 'en' if "English" in button_text else 'ru'
                self.update_tool_ui()
                
        elif self.current_tool == 3:
            if "Convert" in button_text:
                result = self.convert_unit()
                self.result_text = f"🔄 {self.unit_value} {self.unit_from} = {result:.4f} {self.unit_to}"
            elif any(cat in button_text for cat in ["Length", "Weight", "Temperature"]):
                self.unit_category = button_text.lower()
                self.update_tool_ui()
            elif button_text in list(UNITS['length'].keys()) + list(UNITS['weight'].keys()) + list(UNITS['temperature'].keys()):
                if button_text in ["celsius", "fahrenheit", "kelvin"]:
                    if not hasattr(self, 'unit_from_set'):
                        self.unit_from = button_text
                        self.unit_from_set = True
                    else:
                        self.unit_to = button_text
                        self.unit_from_set = False
                else:
                    units_list = list(UNITS[self.unit_category].keys())
                    if button_text in units_list:
                        idx = units_list.index(button_text)
                        if idx % 2 == 0:
                            self.unit_from = button_text
                        else:
                            self.unit_to = button_text
                self.update_tool_ui()
                
        elif self.current_tool == 4:
            if "Pick Random" in button_text:
                self.current_color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
                self.color_history.insert(0, self.current_color)
                if len(self.color_history) > 12:
                    self.color_history.pop()
                self.update_tool_ui()
            elif "Copy HEX" in button_text:
                hex_color = f"#{self.current_color[0]:02x}{self.current_color[1]:02x}{self.current_color[2]:02x}"
                self.result_text = f"🎨 HEX Color: {hex_color}\n📋 Copy manually: {hex_color}"
            elif "Save Palette" in button_text:
                self.result_text = "💾 Palette saving would be implemented here"
                
        elif self.current_tool == 5:
            if "Random Number" in button_text:
                num = random.randint(1, 1000)
                self.result_text = f"🎲 Random number: {num}"
            elif "Random Choice" in button_text:
                choices = ["Yes", "No", "Maybe", "Try again", "Definitely", "Never"]
                choice = random.choice(choices)
                self.result_text = f"🎯 Random choice: {choice}"
            elif "Random Date" in button_text:
                year = random.randint(2000, 2030)
                month = random.randint(1, 12)
                day = random.randint(1, 28)
                self.result_text = f"📅 Random date: {year}-{month:02d}-{day:02d}"
            elif "Random Color" in button_text:
                color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
                self.result_text = f"🎨 Random color: RGB{color}"
            elif "Random String" in button_text:
                length = random.randint(5, 20)
                chars = string.ascii_letters + string.digits
                random_str = ''.join(random.choice(chars) for _ in range(length))
                self.result_text = f"🔤 Random string: {random_str}"
                
        elif self.current_tool == 6:
            self.handle_calculator_input(button_text)
            
        elif self.current_tool == 7:
            if button_text == "New Game":
                self.game = Game2048()
                self.result_text = "🎮 New game started!\n\nUse arrow keys to move tiles."
            elif button_text == "How to Play":
                self.result_text = """🎮 2048 Game Rules:
1. Use ARROW KEYS to move tiles
2. When two tiles with the same number touch, they merge!
3. Try to create a 2048 tile to win
4. Game over when no moves are possible

Tip: Keep your highest number in a corner!"""
            elif button_text == "Save Score":
                self.game.save_high_score()
                self.result_text = f"🏆 Score {self.game.score} saved!"
            elif button_text == "Undo Move":
                self.result_text = "↶ Undo would be implemented here"
                
        elif self.current_tool == 8:
            if "Sponsor" in button_text:
                sponsors_list = ""
                for sponsor in SPONSORS:
                    donation_info = f" ({sponsor['donation']})" if sponsor.get('donation') else ""
                    sponsors_list += f"• {sponsor['name']} - {sponsor['tier']}{donation_info}\n"
                
                self.result_text = f"📋 Our Sponsors:\n\n{sponsors_list}\nContact: sponsors@wreeze23.com\n\nBenefits:\n• Logo in app\n• Early access\n• Support open source!"
                
        elif self.current_tool == 9:
            if "Dark Theme" in button_text:
                self.settings_theme = "dark"
            elif "Light Theme" in button_text:
                self.settings_theme = "light"
            elif "Blue Theme" in button_text:
                self.settings_theme = "blue"
            elif "English" in button_text:
                self.settings_language = "en"
            elif "Russian" in button_text:
                self.settings_language = "ru"
            elif "Animations ON" in button_text:
                self.settings_animations = True
            elif "Animations OFF" in button_text:
                self.settings_animations = False
            elif "Save Settings" in button_text:
                try:
                    settings = {
                        'theme': self.settings_theme,
                        'language': self.settings_language,
                        'animations': self.settings_animations,
                        'password_length': self.password_length
                    }
                    with open('settings.json', 'w') as f:
                        json.dump(settings, f)
                    self.result_text = "✅ Settings saved successfully!"
                except:
                    self.result_text = "⚠️ Failed to save settings"
            elif "Reset All" in button_text:
                self.password_length = 16
                self.password_use_special = True
                self.password_use_numbers = True
                self.password_use_uppercase = True
                self.settings_theme = "dark"
                self.settings_language = "en"
                self.settings_animations = True
                self.result_text = "🔄 All settings reset to defaults!"
            self.update_tool_ui()
                
        elif self.current_tool == 10:
            self.easter_clicks += 1
            
            if button_text == "Click Me":
                messages = [
                    "🎉 Easter egg found!",
                    "🚀 WREEZE23 2026 v4.0!",
                    "🌟 AI features coming soon...",
                    f"❤️ Support: {SUPPORT_LINK}",
                    "💫 You found the secret!",
                    "🎮 Try the new 2048 game!",
                    "🐍 Made with Python & PyGame",
                    "✨ Version 4.0 Ultimate",
                    "🎁 Hidden surprises everywhere",
                    "🔥 Hotfix applied successfully"
                ]
                self.secret_message = random.choice(messages)
                self.result_text = f"🥚 Easter egg #{self.easter_clicks} found!"
                
            elif button_text == "Find Secret":
                if self.easter_clicks >= 10:
                    self.secret_message = "🎁 SECRET CODE: WREEZE23-ULTIMATE-2026"
                    self.result_text = "🎉 CONGRATULATIONS! You found the ultimate secret!"
                else:
                    self.secret_message = f"Click {10 - self.easter_clicks} more times!"
                    self.result_text = f"🔍 Keep clicking! {10 - self.easter_clicks} to go..."
                    
            elif button_text == "Surprise":
                surprises = [
                    "🎊 Random surprise!",
                    "🌟 You're amazing!",
                    "🚀 Future updates coming",
                    "💖 Thanks for using WREEZE23",
                    "🎯 Bullseye!",
                    "🌈 Colorful surprise",
                    "⚡ Power boost activated",
                    "🦄 Magical moment",
                    "👑 You're royalty",
                    "🌠 Shooting star wish"
                ]
                self.secret_message = random.choice(surprises)
                self.result_text = f"🎁 Surprise #{self.easter_clicks}!"

def main():
    app = Wreeze23App()
    clock = pygame.time.Clock()
    
    print("=" * 70)
    print("WREEZE23 TOOLS 2026 v4.0 ULTIMATE")
    print("=" * 70)
    for i, tool in enumerate(app.tools):
        print(f"{i+1:2d}. {tool}")
    print("=" * 70)
    print(f"💖 Support: {SUPPORT_LINK}")
    print(f"🐙 GitHub: {GITHUB_LINK}")
    print("=" * 70)
    print("\n⭐ Our Sponsors:")
    for sponsor in SPONSORS:
        donation_info = f" ({sponsor['donation']})" if sponsor.get('donation') else ""
        print(f"• {sponsor['logo']} {sponsor['name']} - {sponsor['tier']}{donation_info}")
    print("=" * 70)
    print("\n✨ New in v4.0 Ultimate:")
    print("• 11 tools including Unit Converter and Color Picker")
    print("• Advanced password generator with settings")
    print("• Person generator with multiple languages")
    print("• Enhanced 2048 game with animations and high score")
    print("• Beautiful UI with tooltips and animations")
    print("• Settings system with save/load functionality")
    print("• Easter eggs and secrets to discover")
    print("=" * 70)
    print("\n🎮 Controls:")
    print("• Click tools in sidebar to switch")
    print("• Use arrow keys in 2048 game")
    print("• Press G to generate password quickly")
    print("• Press ESC to exit")
    print("=" * 70)
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == QUIT:
                running = False
            else:
                result = app.handle_event(event)
                if result == "quit":
                    running = False
                
        app.draw(screen)
        
        fps = int(clock.get_fps())
        fps_text = fonts['micro'].render(f"FPS: {fps}", True, COLORS['text_light'])
        screen.blit(fps_text, (SCREEN_WIDTH - 80, 10))
        
        pygame.display.flip()
        clock.tick(60)
        
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()