import pygame
import sys
import random
import string
import webbrowser
import time
from datetime import datetime
from pygame.locals import *

pygame.init()

info = pygame.display.Info()
SCREEN_WIDTH = min(1200, info.current_w)
SCREEN_HEIGHT = min(700, info.current_h)

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("WREEZEOS Games Suite v3.2")

SUPPORT_LINK = "https://www.donationalerts.com/r/Wreeze23"
WEBSITE_LINK = "https://github.com/Wreeze23"

COLORS = {
    'os_bg': (18, 18, 35),
    'taskbar': (25, 25, 45),
    'window_bg': (30, 30, 55),
    'window_header': (40, 40, 80),
    'window_border': (80, 80, 160),
    'button_bg': (50, 50, 100),
    'button_hover': (70, 70, 140),
    'primary': (0, 180, 255),
    'secondary': (120, 220, 255),
    'accent': (255, 120, 180),
    'success': (100, 255, 150),
    'warning': (255, 220, 100),
    'error': (255, 100, 100),
    'text': (240, 240, 255),
    'text_light': (200, 200, 220),
    'text_dark': (150, 150, 180),
    'icon_bg': (60, 60, 100),
    'clock_bg': (40, 40, 80),
    'shadow': (0, 0, 0, 150),
    'gold': (255, 215, 0),
    'ttt_x': (255, 100, 150),
    'ttt_o': (100, 200, 255),
    'mine_cell': (60, 60, 80),
    'mine_revealed': (80, 80, 100),
    'mine_flag': (255, 100, 100),
    'mine_bomb': (40, 40, 40),
    'notepad_bg': (35, 35, 60),
}

fonts = {
    'large': pygame.font.Font(None, 36),
    'title': pygame.font.Font(None, 28),
    'heading': pygame.font.Font(None, 24),
    'normal': pygame.font.Font(None, 20),
    'small': pygame.font.Font(None, 16),
    'tiny': pygame.font.Font(None, 14),
    'notepad': pygame.font.Font(None, 18),
}

FIRST_NAMES_EN = ["Alexander", "Michael", "Christopher", "Matthew", "Joshua"]
LAST_NAMES_EN = ["Smith", "Johnson", "Williams", "Brown", "Jones"]
DOMAINS = ["gmail.com", "yahoo.com", "outlook.com"]
CITIES_EN = ["New York", "Los Angeles", "Chicago"]
JOB_TITLES_EN = ["Software Developer", "Graphic Designer", "Project Manager"]

SPONSORS = [
    {"name": "GitHub", "tier": "Platinum", "since": 2023},
    {"name": "DigitalOcean", "tier": "Gold", "since": 2024},
    {"name": "JetBrains", "tier": "Gold", "since": 2024},
    {"name": "Python Software", "tier": "Silver", "since": 2024},
    {"name": "WREEZE Labs", "tier": "Founder", "since": 2022},
    {"name": "@Maxim_pytho", "tier": "Supporter", "since": 2026, "donation": "100₽"},
    {"name": "NEW SPONSOR 2026", "tier": "Platinum", "since": 2026},
]

class Taskbar:
    def __init__(self):
        self.height = 40
        
    def draw(self, surface):
        taskbar_rect = pygame.Rect(0, SCREEN_HEIGHT - self.height, SCREEN_WIDTH, self.height)
        pygame.draw.rect(surface, COLORS['taskbar'], taskbar_rect)
        
        pygame.draw.line(surface, COLORS['primary'], 
                        (0, SCREEN_HEIGHT - self.height),
                        (SCREEN_WIDTH, SCREEN_HEIGHT - self.height), 2)
        
        start_rect = pygame.Rect(5, SCREEN_HEIGHT - self.height + 5, 100, self.height - 10)
        pygame.draw.rect(surface, COLORS['button_bg'], start_rect, border_radius=6)
        
        start_text = fonts['small'].render("WREEZE23", True, COLORS['primary'])
        surface.blit(start_text, (start_rect.x + 10, start_rect.centery - start_text.get_height()//2))
        
        now = datetime.now()
        time_text = now.strftime("%H:%M:%S")
        clock_surf = fonts['small'].render(time_text, True, COLORS['text'])
        clock_rect = clock_surf.get_rect(center=(SCREEN_WIDTH - 60, SCREEN_HEIGHT - self.height//2))
        surface.blit(clock_surf, clock_rect)

class DesktopIcon:
    def __init__(self, x, y, icon, label, app_id):
        self.rect = pygame.Rect(x, y, 70, 80)
        self.icon = icon
        self.label = label
        self.app_id = app_id
        self.selected = False
        
    def draw(self, surface):
        if self.selected:
            pygame.draw.rect(surface, COLORS['primary'], self.rect.inflate(10, 10), 2, border_radius=8)
        
        icon_rect = pygame.Rect(self.rect.x, self.rect.y, 70, 50)
        pygame.draw.rect(surface, COLORS['icon_bg'], icon_rect, border_radius=8)
        
        icon_surf = fonts['heading'].render(self.icon, True, COLORS['text'])
        surface.blit(icon_surf, (icon_rect.centerx - icon_surf.get_width()//2,
                                icon_rect.centery - icon_surf.get_height()//2))
        
        label_surf = fonts['tiny'].render(self.label, True, COLORS['text'])
        surface.blit(label_surf, (self.rect.centerx - label_surf.get_width()//2,
                                 self.rect.bottom - 20))
        
    def check_click(self, pos):
        clicked = self.rect.collidepoint(pos)
        if clicked:
            self.selected = True
        return clicked

class Window:
    def __init__(self, title, width, height, app_icon="📁", app_id=None):
        self.title = title
        self.width = min(width, SCREEN_WIDTH - 100)
        self.height = min(height, SCREEN_HEIGHT - 100)
        self.x = random.randint(50, SCREEN_WIDTH - self.width - 50)
        self.y = random.randint(50, SCREEN_HEIGHT - self.height - 100)
        self.app_icon = app_icon
        self.app_id = app_id
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)
        self.header_height = 35
        self.active = True
        
    def draw(self, surface):
        if not self.active:
            return None
            
        shadow_rect = pygame.Rect(self.x - 3, self.y - 3, self.width + 6, self.height + 6)
        pygame.draw.rect(surface, COLORS['shadow'], shadow_rect, border_radius=10)
        
        pygame.draw.rect(surface, COLORS['window_bg'], self.rect, border_radius=10)
        pygame.draw.rect(surface, COLORS['window_border'], self.rect, 2, border_radius=10)
        
        header_rect = pygame.Rect(self.x, self.y, self.width, self.header_height)
        pygame.draw.rect(surface, COLORS['window_header'], header_rect, 
                        border_top_left_radius=10, border_top_right_radius=10)
        
        icon_text = fonts['small'].render(self.app_icon, True, COLORS['text'])
        surface.blit(icon_text, (self.x + 10, self.y + 8))
        
        title_surf = fonts['heading'].render(self.title, True, COLORS['text'])
        surface.blit(title_surf, (self.x + 40, self.y + 8))
        
        close_rect = pygame.Rect(self.x + self.width - 35, self.y + 8, 20, 20)
        pygame.draw.rect(surface, COLORS['error'], close_rect, border_radius=4)
        close_x = fonts['tiny'].render("×", True, COLORS['text'])
        surface.blit(close_x, (close_rect.centerx - close_x.get_width()//2, 
                              close_rect.centery - close_x.get_height()//2))
        
        content_rect = pygame.Rect(self.x, self.y + self.header_height, 
                                  self.width, self.height - self.header_height)
        return content_rect
        
    def check_close(self, pos):
        close_rect = pygame.Rect(self.x + self.width - 35, self.y + 8, 20, 20)
        return close_rect.collidepoint(pos)

class Calculator:
    def __init__(self):
        self.display = "0"
        self.memory = 0
        self.operator = ""
        self.waiting_for_operand = False
        self.last_result = 0
        
    def clear(self):
        self.display = "0"
        self.operator = ""
        self.waiting_for_operand = False
        
    def input_digit(self, digit):
        if self.waiting_for_operand:
            self.display = digit
            self.waiting_for_operand = False
        else:
            if self.display == "0":
                self.display = digit
            else:
                self.display += digit
                
    def input_decimal(self):
        if self.waiting_for_operand:
            self.display = "0."
            self.waiting_for_operand = False
        elif "." not in self.display:
            self.display += "."
            
    def perform_operation(self, next_operator):
        if self.operator and not self.waiting_for_operand:
            self.calculate()
            
        self.last_result = float(self.display)
        self.operator = next_operator
        self.waiting_for_operand = True
        
    def calculate(self):
        if self.operator and not self.waiting_for_operand:
            try:
                current = float(self.display)
                
                if self.operator == "+":
                    result = self.last_result + current
                elif self.operator == "-":
                    result = self.last_result - current
                elif self.operator == "*":
                    result = self.last_result * current
                elif self.operator == "/":
                    if current != 0:
                        result = self.last_result / current
                    else:
                        self.display = "Error"
                        self.operator = ""
                        self.waiting_for_operand = False
                        return
                
                # Форматирование результата
                if result.is_integer():
                    self.display = str(int(result))
                else:
                    self.display = str(round(result, 10)).rstrip('0').rstrip('.')
                
                self.last_result = result
                self.operator = ""
                self.waiting_for_operand = True
                
            except:
                self.display = "Error"
                self.operator = ""
                self.waiting_for_operand = False
                
    def delete_last(self):
        if len(self.display) > 1:
            self.display = self.display[:-1]
        else:
            self.display = "0"
            
    def memory_add(self):
        try:
            self.memory += float(self.display)
        except:
            pass
            
    def memory_recall(self):
        if self.memory != 0:
            self.display = str(int(self.memory) if self.memory.is_integer() else self.memory)
            
    def memory_clear(self):
        self.memory = 0

class TicTacToeGame:
    def __init__(self):
        self.board = [['' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'
        self.winner = None
        self.game_over = False
        self.moves = 0
        
    def reset(self):
        self.board = [['' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'
        self.winner = None
        self.game_over = False
        self.moves = 0
    
    def make_move(self, row, col):
        if self.board[row][col] == '' and not self.game_over:
            self.board[row][col] = self.current_player
            self.moves += 1
            
            if self.check_win(row, col):
                self.winner = self.current_player
                self.game_over = True
            elif self.moves == 9:
                self.game_over = True
            else:
                self.current_player = 'O' if self.current_player == 'X' else 'X'
            return True
        return False
    
    def check_win(self, row, col):
        
        if all(self.board[row][c] == self.current_player for c in range(3)):
            return True
        
        
        if all(self.board[r][col] == self.current_player for r in range(3)):
            return True
        
        
        if row == col and all(self.board[i][i] == self.current_player for i in range(3)):
            return True
        
        if row + col == 2 and all(self.board[i][2-i] == self.current_player for i in range(3)):
            return True
        
        return False
    
    def draw(self, surface, x, y, size):
        cell_size = size // 3
        
        
        pygame.draw.rect(surface, COLORS['window_bg'], (x, y, size, size), border_radius=10)
        pygame.draw.rect(surface, COLORS['window_border'], (x, y, size, size), 3, border_radius=10)
        
        
        for i in range(1, 3):
            pygame.draw.line(surface, COLORS['window_border'], 
                           (x + i * cell_size, y), 
                           (x + i * cell_size, y + size), 2)
            pygame.draw.line(surface, COLORS['window_border'], 
                           (x, y + i * cell_size), 
                           (x + size, y + i * cell_size), 2)
        
        
        for row in range(3):
            for col in range(3):
                cell_x = x + col * cell_size + cell_size // 2
                cell_y = y + row * cell_size + cell_size // 2
                
                if self.board[row][col] == 'X':
                    line_len = cell_size // 2 - 10
                    pygame.draw.line(surface, COLORS['ttt_x'], 
                                   (cell_x - line_len, cell_y - line_len),
                                   (cell_x + line_len, cell_y + line_len), 6)
                    pygame.draw.line(surface, COLORS['ttt_x'], 
                                   (cell_x + line_len, cell_y - line_len),
                                   (cell_x - line_len, cell_y + line_len), 6)
                    
                elif self.board[row][col] == 'O':
                    radius = cell_size // 2 - 10
                    pygame.draw.circle(surface, COLORS['ttt_o'], 
                                     (cell_x, cell_y), radius, 6)

class MinesweeperGame:
    def __init__(self, rows=9, cols=9, mines=10):
        self.rows = rows
        self.cols = cols
        self.mines = mines
        self.grid = []
        self.revealed = []
        self.flags = []
        self.game_over = False
        self.win = False
        self.first_click = True
        self.reset()
    
    def reset(self):
        self.grid = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        self.revealed = [[False for _ in range(self.cols)] for _ in range(self.rows)]
        self.flags = [[False for _ in range(self.cols)] for _ in range(self.rows)]
        self.game_over = False
        self.win = False
        self.first_click = True
    
    def place_mines(self, first_row, first_col):
        positions = [(r, c) for r in range(self.rows) for c in range(self.cols)]
        positions.remove((first_row, first_col))
        
        mine_positions = random.sample(positions, self.mines)
        for r, c in mine_positions:
            self.grid[r][c] = -1
        
        for r in range(self.rows):
            for c in range(self.cols):
                if self.grid[r][c] == -1:
                    continue
                
                mine_count = 0
                for dr in [-1, 0, 1]:
                    for dc in [-1, 0, 1]:
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < self.rows and 0 <= nc < self.cols:
                            if self.grid[nr][nc] == -1:
                                mine_count += 1
                self.grid[r][c] = mine_count
    
    def reveal(self, row, col):
        if not (0 <= row < self.rows and 0 <= col < self.cols):
            return False
        
        if self.flags[row][col] or self.revealed[row][col]:
            return False
        
        if self.first_click:
            self.place_mines(row, col)
            self.first_click = False
        
        self.revealed[row][col] = True
        
        if self.grid[row][col] == -1:
            self.game_over = True
            return True
        
        if self.grid[row][col] == 0:
            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    if dr == 0 and dc == 0:
                        continue
                    nr, nc = row + dr, col + dc
                    if 0 <= nr < self.rows and 0 <= nc < self.cols:
                        if not self.revealed[nr][nc] and not self.flags[nr][nc]:
                            self.reveal(nr, nc)
        
        self.check_win()
        return True
    
    def toggle_flag(self, row, col):
        if not self.revealed[row][col]:
            self.flags[row][col] = not self.flags[row][col]
            self.check_win()
            return True
        return False
    
    def check_win(self):
        for r in range(self.rows):
            for c in range(self.cols):
                if self.grid[r][c] != -1 and not self.revealed[r][c]:
                    return False
                if self.grid[r][c] == -1 and not self.flags[r][c]:
                    return False
        self.win = True
        self.game_over = True
        return True
    
    def draw(self, surface, x, y, cell_size=30):
        for r in range(self.rows):
            for c in range(self.cols):
                rect = pygame.Rect(x + c * cell_size, y + r * cell_size, cell_size, cell_size)
                
                if self.revealed[r][c]:
                    color = COLORS['mine_revealed']
                    pygame.draw.rect(surface, color, rect)
                    pygame.draw.rect(surface, COLORS['window_border'], rect, 1)
                    
                    if self.grid[r][c] == -1:
                        pygame.draw.circle(surface, COLORS['mine_bomb'], rect.center, cell_size // 3)
                    elif self.grid[r][c] > 0:
                        number_colors = [
                            COLORS['text'],
                            (0, 0, 255),
                            (0, 128, 0),
                            (255, 0, 0),
                            (0, 0, 128),
                            (128, 0, 0),
                            (64, 224, 208),
                            (0, 0, 0),
                            (128, 128, 128),
                        ]
                        num_text = fonts['small'].render(str(self.grid[r][c]), True, number_colors[self.grid[r][c]])
                        surface.blit(num_text, num_text.get_rect(center=rect.center))
                else:
                    color = COLORS['mine_cell']
                    pygame.draw.rect(surface, color, rect)
                    pygame.draw.rect(surface, COLORS['window_border'], rect, 1)
                    
                    if self.flags[r][c]:
                        pygame.draw.polygon(surface, COLORS['mine_flag'], [
                            (rect.centerx, rect.top + 5),
                            (rect.right - 5, rect.bottom - 5),
                            (rect.left + 5, rect.bottom - 5)
                        ])
        
        mines_left = self.mines - sum(sum(row) for row in self.flags)
        info_text = f"Мин: {mines_left}"
        text_surf = fonts['small'].render(info_text, True, COLORS['text'])
        surface.blit(text_surf, (x, y - 30))

class Notepad:
    def __init__(self):
        self.text = "Добро пожаловать в WREEZEOS Блокнот!\n\n"
        self.text += "Это простой текстовый редактор с поддержкой:\n"
        self.text += "• Ввода текста\n• Прокрутки\n• Сохранения заметок\n\n"
        self.text += "Для использования:\n"
        self.text += "1. Просто начните печатать\n"
        self.text += "2. Используйте колесико мыши для прокрутки\n"
        self.text += "3. Нажмите 'Сохранить' чтобы сохранить заметку\n\n"
        self.text += "Создано @wreeze23 для WREEZEOS v3.2\n"
        self.cursor_pos = len(self.text)
        self.scroll_offset = 0
        self.cursor_visible = True
        self.cursor_timer = 0
        self.saved = False
        
    def update(self, dt):
        self.cursor_timer += dt
        if self.cursor_timer >= 0.5:
            self.cursor_visible = not self.cursor_visible
            self.cursor_timer = 0
    
    def add_text(self, char):
        self.text = self.text[:self.cursor_pos] + char + self.text[self.cursor_pos:]
        self.cursor_pos += 1
        self.saved = False
    
    def delete_char(self):
        if self.cursor_pos > 0:
            self.text = self.text[:self.cursor_pos-1] + self.text[self.cursor_pos:]
            self.cursor_pos -= 1
            self.saved = False
    
    def move_cursor(self, direction):
        if direction == "left" and self.cursor_pos > 0:
            self.cursor_pos -= 1
        elif direction == "right" and self.cursor_pos < len(self.text):
            self.cursor_pos += 1
    
    def save_note(self):
        try:
            with open(f"note_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt", "w", encoding="utf-8") as f:
                f.write(self.text)
            self.saved = True
            return True
        except:
            return False
    
    def draw(self, surface, rect):
        # Фон блокнота
        pygame.draw.rect(surface, COLORS['notepad_bg'], rect)
        pygame.draw.rect(surface, COLORS['window_border'], rect, 1)
        
        # Линии блокнота
        line_height = 25
        start_y = rect.y + 10
        for i in range((rect.height - 20) // line_height):
            y = start_y + i * line_height
            if i % 2 == 0:
                line_color = (40, 40, 70)
            else:
                line_color = (35, 35, 65)
            pygame.draw.line(surface, line_color, (rect.x + 5, y), (rect.right - 5, y), 1)
        
        # Текст с прокруткой
        text_area = pygame.Rect(rect.x + 20, rect.y + 10, rect.width - 40, rect.height - 50)
        text_surface = pygame.Surface((text_area.width, max(text_area.height, len(self.text.split('\n')) * 25)))
        text_surface.fill(COLORS['notepad_bg'])
        
        # Разбиваем текст на строки
        lines = self.text.split('\n')
        y_offset = 0
        
        for line_idx, line in enumerate(lines):
            if y_offset + 25 < self.scroll_offset:
                y_offset += 25
                continue
                
            if y_offset > self.scroll_offset + text_area.height:
                break
                
            line_y = y_offset - self.scroll_offset
            
            # Рисуем строку
            line_surf = fonts['notepad'].render(line, True, COLORS['text'])
            text_surface.blit(line_surf, (0, line_y))
            y_offset += 25
        
        # Курсор
        if self.cursor_visible:
            cursor_x = 0
            cursor_y = 0
            lines_before_cursor = self.text[:self.cursor_pos].split('\n')
            for i, line in enumerate(lines_before_cursor):
                if i == len(lines_before_cursor) - 1:
                    cursor_x = len(line) * 8
                cursor_y += 25
            
            cursor_y -= self.scroll_offset
            if 0 <= cursor_y < text_area.height:
                pygame.draw.line(text_surface, COLORS['primary'], 
                               (cursor_x, cursor_y),
                               (cursor_x, cursor_y + 20), 2)
        
        surface.blit(text_surface, text_area, (0, 0, text_area.width, text_area.height))
        
        # Статус сохранения
        status_text = "✓ Сохранено" if self.saved else "● Не сохранено"
        status_color = COLORS['success'] if self.saved else COLORS['warning']
        status_surf = fonts['tiny'].render(status_text, True, status_color)
        surface.blit(status_surf, (rect.x + 10, rect.bottom - 30))

class PasswordGenerator:
    def __init__(self):
        self.length = 12
        
    def generate(self, length=12):
        characters = string.ascii_letters + string.digits + "!@#$%^&*"
        return ''.join(random.choice(characters) for _ in range(length))

class WREEZEOSApp:
    def __init__(self):
        self.state = "booting"
        self.boot_progress = 0
        self.boot_messages = [
            "Инициализация ядра...",
            "Загрузка системных служб...",
            "Подключение к сети...",
            "Загрузка приложений...",
            "Запуск игрового модуля...",
            "Готово!"
        ]
        self.current_boot_message = 0
        
        self.taskbar = Taskbar()
        self.desktop_icons = []
        self.windows = []
        
        self.password_gen = PasswordGenerator()
        
        self.setup_desktop()
        
        self.boot_timer = 0
        self.start_time = time.time()
        self.cursor_timer = 0
        
    def setup_desktop(self):
        apps = [
            ("🔐", "Пароли", "password"),
            ("📧", "Email", "email"),
            ("👤", "Профили", "person"),
            ("🧮", "Калькулятор", "calculator"),
            ("🎮", "Крестики-Нолики", "tictactoe"),
            ("💣", "Сапёр", "minesweeper"),
            ("📝", "Блокнот", "notepad"),
            ("⭐", "Спонсоры", "sponsors"),
            ("💻", "Терминал", "terminal"),
            ("🌐", "Браузер", "browser"),
        ]
        
        positions = [(30 + (i % 4) * 100, 50 + (i // 4) * 100) for i in range(len(apps))]
        
        for (icon, label, app_id), (x, y) in zip(apps, positions):
            self.desktop_icons.append(DesktopIcon(x, y, icon, label, app_id))
            
    def boot_system(self):
        self.boot_timer += 1
        
        if self.boot_timer % 40 == 0 and self.current_boot_message < len(self.boot_messages):
            self.current_boot_message += 1
            self.boot_progress = (self.current_boot_message / len(self.boot_messages)) * 100
            
        if self.boot_progress >= 100:
            self.state = "desktop"
            
    def create_app_window(self, app_id):
        app_info = {
            "password": ("Генератор паролей", 500, 400, "🔐"),
            "email": ("Генератор Email", 500, 350, "📧"),
            "person": ("Генератор профилей", 550, 400, "👤"),
            "calculator": ("Калькулятор", 400, 450, "🧮"),
            "tictactoe": ("Крестики-Нолики", 450, 500, "🎮"),
            "minesweeper": ("Сапёр", 350, 400, "💣"),
            "notepad": ("Блокнот", 600, 500, "📝"),
            "sponsors": ("Спонсоры", 600, 450, "⭐"),
            "terminal": ("Терминал", 600, 400, "💻"),
            "browser": ("Браузер", 650, 500, "🌐"),
        }
        
        if app_id in app_info:
            title, width, height, icon = app_info[app_id]
            window = Window(title, width, height, icon, app_id)
            self.windows.append(window)
            
            if app_id == "calculator":
                window.calculator = Calculator()
            elif app_id == "tictactoe":
                window.game = TicTacToeGame()
            elif app_id == "minesweeper":
                window.game = MinesweeperGame()
            elif app_id == "notepad":
                window.notepad = Notepad()
                
            return window
            
        return None
        
    def draw_boot_screen(self, surface):
        surface.fill(COLORS['os_bg'])
        
        logo = fonts['large'].render("WREEZEOS Games Suite", True, COLORS['primary'])
        surface.blit(logo, (SCREEN_WIDTH//2 - logo.get_width()//2, SCREEN_HEIGHT//4))
        
        version = fonts['small'].render("Версия 3.2 | Classic Edition", True, COLORS['secondary'])
        surface.blit(version, (SCREEN_WIDTH//2 - version.get_width()//2, SCREEN_HEIGHT//4 + 50))
        
        subtitle = fonts['small'].render("Классические игры с современной графикой", True, COLORS['accent'])
        surface.blit(subtitle, (SCREEN_WIDTH//2 - subtitle.get_width()//2, SCREEN_HEIGHT//4 + 90))
        
        message_y = SCREEN_HEIGHT // 2
        for i in range(min(self.current_boot_message + 1, len(self.boot_messages))):
            color = COLORS['text'] if i < self.current_boot_message else COLORS['text_light']
            msg = fonts['normal'].render(self.boot_messages[i], True, color)
            surface.blit(msg, (SCREEN_WIDTH//2 - msg.get_width()//2, message_y + i * 35))
            
        bar_width = 300
        bar_height = 15
        bar_x = SCREEN_WIDTH//2 - bar_width//2
        bar_y = SCREEN_HEIGHT - 100
        
        pygame.draw.rect(surface, COLORS['window_bg'], 
                        (bar_x, bar_y, bar_width, bar_height), border_radius=8)
        
        fill_width = int(bar_width * (self.boot_progress / 100))
        pygame.draw.rect(surface, COLORS['primary'], 
                        (bar_x, bar_y, fill_width, bar_height), border_radius=8)
        
        percent_text = fonts['small'].render(f"{int(self.boot_progress)}%", True, COLORS['text'])
        surface.blit(percent_text, (SCREEN_WIDTH//2 - percent_text.get_width()//2, bar_y + 20))
        
        footer = fonts['tiny'].render("© 2026 WREEZE23 | Классика в современном стиле", True, COLORS['text_dark'])
        surface.blit(footer, (SCREEN_WIDTH//2 - footer.get_width()//2, SCREEN_HEIGHT - 30))
        
    def draw_desktop(self, surface):
        # Градиентный фон
        for y in range(SCREEN_HEIGHT):
            color_factor = y / SCREEN_HEIGHT
            r = int(18 + color_factor * 10)
            g = int(18 + color_factor * 10)
            b = int(35 + color_factor * 20)
            pygame.draw.line(surface, (r, g, b), (0, y), (SCREEN_WIDTH, y))
        
        for icon in self.desktop_icons:
            icon.draw(surface)
            
        self.taskbar.draw(surface)
        
    def draw_app_window(self, surface, window, app_id):
        content_rect = window.draw(surface)
        
        if content_rect:
            if app_id == "password":
                self.draw_password_app(surface, content_rect, window)
            elif app_id == "email":
                self.draw_email_app(surface, content_rect, window)
            elif app_id == "person":
                self.draw_person_app(surface, content_rect, window)
            elif app_id == "calculator":
                self.draw_calculator_app(surface, content_rect, window)
            elif app_id == "tictactoe":
                self.draw_tictactoe_app(surface, content_rect, window)
            elif app_id == "minesweeper":
                self.draw_minesweeper_app(surface, content_rect, window)
            elif app_id == "notepad":
                self.draw_notepad_app(surface, content_rect, window)
            elif app_id == "sponsors":
                self.draw_sponsors_app(surface, content_rect, window)
            elif app_id == "terminal":
                self.draw_terminal_app(surface, content_rect, window)
            elif app_id == "browser":
                self.draw_browser_app(surface, content_rect, window)
    
    def draw_password_app(self, surface, rect, window):
        if not hasattr(window, 'password'):
            window.password = self.password_gen.generate(16)
        
        title = fonts['heading'].render("Генератор паролей", True, COLORS['primary'])
        surface.blit(title, (rect.x + 20, rect.y + 20))
        
        pass_rect = pygame.Rect(rect.x + 20, rect.y + 70, rect.width - 40, 40)
        pygame.draw.rect(surface, COLORS['window_header'], pass_rect, border_radius=8)
        
        pass_text = fonts['normal'].render(window.password, True, COLORS['text'])
        surface.blit(pass_text, (pass_rect.x + 10, pass_rect.centery - pass_text.get_height()//2))
        
        btn_rect = pygame.Rect(rect.x + 20, rect.y + 130, 200, 35)
        pygame.draw.rect(surface, COLORS['primary'], btn_rect, border_radius=8)
        btn_text = fonts['small'].render("Сгенерировать", True, COLORS['text'])
        surface.blit(btn_text, (btn_rect.centerx - btn_text.get_width()//2,
                               btn_rect.centery - btn_text.get_height()//2))
        
        info = [
            f"Длина: {len(window.password)} символов",
            "Содержит: буквы, цифры, символы",
            "Сложность: высокая"
        ]
        
        for i, text in enumerate(info):
            info_text = fonts['tiny'].render(text, True, COLORS['text_light'])
            surface.blit(info_text, (rect.x + 20, rect.y + 180 + i * 25))
    
    def draw_email_app(self, surface, rect, window):
        if not hasattr(window, 'email'):
            first = random.choice(FIRST_NAMES_EN).lower()
            last = random.choice(LAST_NAMES_EN).lower()
            domain = random.choice(DOMAINS)
            window.email = f"{first}.{last}@{domain}"
        
        title = fonts['heading'].render("Генератор Email", True, COLORS['primary'])
        surface.blit(title, (rect.x + 20, rect.y + 20))
        
        email_rect = pygame.Rect(rect.x + 20, rect.y + 70, rect.width - 40, 40)
        pygame.draw.rect(surface, COLORS['window_header'], email_rect, border_radius=8)
        
        email_text = fonts['normal'].render(window.email, True, COLORS['text'])
        surface.blit(email_text, (email_rect.x + 10, email_rect.centery - email_text.get_height()//2))
    
    def draw_person_app(self, surface, rect, window):
        if not hasattr(window, 'person'):
            window.person = {
                'name': f"{random.choice(FIRST_NAMES_EN)} {random.choice(LAST_NAMES_EN)}",
                'city': random.choice(CITIES_EN),
                'job': random.choice(JOB_TITLES_EN)
            }
        
        title = fonts['heading'].render("Генератор профилей", True, COLORS['primary'])
        surface.blit(title, (rect.x + 20, rect.y + 20))
        
        card_rect = pygame.Rect(rect.x + 20, rect.y + 70, rect.width - 40, 120)
        pygame.draw.rect(surface, COLORS['window_header'], card_rect, border_radius=10)
        
        info = [
            f"Имя: {window.person['name']}",
            f"Город: {window.person['city']}",
            f"Профессия: {window.person['job']}"
        ]
        
        for i, text in enumerate(info):
            info_text = fonts['small'].render(text, True, COLORS['text'])
            surface.blit(info_text, (card_rect.x + 20, card_rect.y + 20 + i * 30))
    
    def draw_calculator_app(self, surface, rect, window):
        title = fonts['heading'].render("Калькулятор", True, COLORS['primary'])
        surface.blit(title, (rect.x + 20, rect.y + 20))
        
        # Дисплей
        display_rect = pygame.Rect(rect.x + 20, rect.y + 70, rect.width - 40, 50)
        pygame.draw.rect(surface, COLORS['window_header'], display_rect, border_radius=8)
        
        display_text = fonts['normal'].render(window.calculator.display, True, COLORS['text'])
        surface.blit(display_text, (display_rect.right - 10 - display_text.get_width(),
                                   display_rect.centery - display_text.get_height()//2))
        
        # Кнопки калькулятора
        buttons = [
            ['7', '8', '9', '/', 'C'],
            ['4', '5', '6', '*', '⌫'],
            ['1', '2', '3', '-', 'M+'],
            ['0', '.', '=', '+', 'MR']
        ]
        
        btn_size = 45
        start_x = rect.x + 30
        start_y = rect.y + 140
        
        for row_idx, row in enumerate(buttons):
            for col_idx, btn in enumerate(row):
                x = start_x + col_idx * (btn_size + 10)
                y = start_y + row_idx * (btn_size + 10)
                
                btn_rect = pygame.Rect(x, y, btn_size, btn_size)
                
                # Определение цвета кнопки
                if btn in ['C', '⌫']:
                    color = COLORS['error']
                elif btn in ['M+', 'MR']:
                    color = COLORS['warning']
                elif btn == '=':
                    color = COLORS['success']
                elif btn in ['+', '-', '*', '/']:
                    color = COLORS['accent']
                else:
                    color = COLORS['button_bg']
                
                pygame.draw.rect(surface, color, btn_rect, border_radius=6)
                
                btn_text = fonts['small'].render(btn, True, COLORS['text'])
                surface.blit(btn_text, (btn_rect.centerx - btn_text.get_width()//2,
                                       btn_rect.centery - btn_text.get_height()//2))
    
    def draw_tictactoe_app(self, surface, rect, window):
        title = fonts['heading'].render("Крестики-Нолики", True, COLORS['primary'])
        surface.blit(title, (rect.x + 20, rect.y + 20))
        
        # Статус игры
        if window.game.game_over:
            if window.game.winner:
                status = f"Победил {window.game.winner}!"
                color = COLORS['success']
            else:
                status = "Ничья!"
                color = COLORS['warning']
        else:
            status = f"Ходит: {window.game.current_player}"
            color = COLORS['ttt_x'] if window.game.current_player == 'X' else COLORS['ttt_o']
        
        status_surf = fonts['normal'].render(status, True, color)
        surface.blit(status_surf, (rect.x + 20, rect.y + 60))
        
        # Игровое поле
        board_size = 250
        board_x = rect.x + (rect.width - board_size) // 2
        board_y = rect.y + 110
        
        window.game.draw(surface, board_x, board_y, board_size)
        
        # Кнопка новой игры
        if window.game.game_over:
            btn_rect = pygame.Rect(rect.x + 20, rect.bottom - 50, rect.width - 40, 35)
            pygame.draw.rect(surface, COLORS['primary'], btn_rect, border_radius=8)
            btn_text = fonts['small'].render("Новая игра", True, COLORS['text'])
            surface.blit(btn_text, (btn_rect.centerx - btn_text.get_width()//2,
                                   btn_rect.centery - btn_text.get_height()//2))
        
        # Правила
        rules = "Правила: 3 в ряд по горизонтали, вертикали или диагонали"
        rules_surf = fonts['tiny'].render(rules, True, COLORS['text_light'])
        surface.blit(rules_surf, (rect.x + 20, rect.bottom - 80))
    
    def draw_minesweeper_app(self, surface, rect, window):
        title = fonts['heading'].render("Сапёр", True, COLORS['primary'])
        surface.blit(title, (rect.x + 20, rect.y + 20))
        
        # Статус игры
        if window.game.game_over:
            if window.game.win:
                status = "Победа! 🎉"
                color = COLORS['success']
            else:
                status = "Поражение! 💥"
                color = COLORS['error']
        else:
            status = "Игра продолжается..."
            color = COLORS['text']
        
        status_surf = fonts['normal'].render(status, True, color)
        surface.blit(status_surf, (rect.x + 20, rect.y + 60))
        
        # Игровое поле
        cell_size = 25
        board_width = window.game.cols * cell_size
        board_height = window.game.rows * cell_size
        board_x = rect.x + (rect.width - board_width) // 2
        board_y = rect.y + 100
        
        window.game.draw(surface, board_x, board_y, cell_size)
        
        # Управление
        controls = [
            "ЛКМ - открыть ячейку",
            "ПКМ - поставить/убрать флаг",
            "Кнопка ниже - новая игра"
        ]
        
        for i, text in enumerate(controls):
            control_surf = fonts['tiny'].render(text, True, COLORS['text_light'])
            surface.blit(control_surf, (rect.x + 20, rect.bottom - 100 + i * 20))
        
        # Кнопка новой игры
        btn_rect = pygame.Rect(rect.x + 20, rect.bottom - 50, rect.width - 40, 35)
        pygame.draw.rect(surface, COLORS['primary'], btn_rect, border_radius=8)
        btn_text = fonts['small'].render("Новая игра", True, COLORS['text'])
        surface.blit(btn_text, (btn_rect.centerx - btn_text.get_width()//2,
                               btn_rect.centery - btn_text.get_height()//2))
    
    def draw_notepad_app(self, surface, rect, window):
        title = fonts['heading'].render("Блокнот", True, COLORS['primary'])
        surface.blit(title, (rect.x + 20, rect.y + 20))
        
        # Поле для текста
        text_rect = pygame.Rect(rect.x + 20, rect.y + 70, rect.width - 40, rect.height - 120)
        pygame.draw.rect(surface, COLORS['window_header'], text_rect, border_radius=8)
        
        window.notepad.draw(surface, text_rect)
        
        # Кнопки
        save_rect = pygame.Rect(rect.x + 20, rect.bottom - 45, 120, 35)
        pygame.draw.rect(surface, COLORS['success'], save_rect, border_radius=8)
        save_text = fonts['small'].render("Сохранить", True, COLORS['text'])
        surface.blit(save_text, (save_rect.centerx - save_text.get_width()//2,
                                save_rect.centery - save_text.get_height()//2))
        
        clear_rect = pygame.Rect(rect.x + 150, rect.bottom - 45, 120, 35)
        pygame.draw.rect(surface, COLORS['warning'], clear_rect, border_radius=8)
        clear_text = fonts['small'].render("Очистить", True, COLORS['text'])
        surface.blit(clear_text, (clear_rect.centerx - clear_text.get_width()//2,
                                 clear_rect.centery - clear_text.get_height()//2))
        
        info_text = fonts['tiny'].render("Просто начните печатать...", True, COLORS['text_light'])
        surface.blit(info_text, (rect.x + 20, rect.y + 50))
    
    def draw_sponsors_app(self, surface, rect, window):
        title = fonts['heading'].render("Спонсоры", True, COLORS['gold'])
        surface.blit(title, (rect.x + 20, rect.y + 20))
        
        # Информация о проекте
        project_info = "WREEZEOS Games Suite v3.2"
        project_text = fonts['normal'].render(project_info, True, COLORS['primary'])
        surface.blit(project_text, (rect.x + 20, rect.y + 60))
        
        description = "Классические игры с современной графикой"
        desc_text = fonts['small'].render(description, True, COLORS['text_light'])
        surface.blit(desc_text, (rect.x + 20, rect.y + 90))
        
        creator = "Создатель: @wreeze23"
        creator_text = fonts['small'].render(creator, True, COLORS['accent'])
        surface.blit(creator_text, (rect.x + 20, rect.y + 120))
        
        list_y = rect.y + 160
        for i, sponsor in enumerate(SPONSORS):
            if sponsor.get('tier') == 'Platinum':
                color = COLORS['gold']
                icon = "🏆"
            elif sponsor.get('tier') == 'Gold':
                color = COLORS['warning']
                icon = "⭐"
            elif sponsor.get('tier') == 'Silver':
                color = COLORS['text_light']
                icon = "✨"
            elif sponsor.get('tier') == 'Supporter':
                color = COLORS['accent']
                icon = "❤️"
            else:
                color = COLORS['text_light']
                icon = "👑"
            
            sponsor_text = fonts['small'].render(
                f"{icon} {sponsor['name']} - {sponsor['tier']}", 
                True, color
            )
            surface.blit(sponsor_text, (rect.x + 20, list_y + i * 35))
            
            if sponsor.get('donation'):
                donation_text = fonts['tiny'].render(
                    f"  Донат: {sponsor['donation']}", 
                    True, COLORS['success']
                )
                surface.blit(donation_text, (rect.x + 40, list_y + i * 35 + 20))
        
        footer_y = rect.bottom - 80
        
        support_rect = pygame.Rect(rect.x + 20, footer_y, 250, 30)
        pygame.draw.rect(surface, COLORS['button_bg'], support_rect, border_radius=6)
        support_text = fonts['small'].render("💖 Поддержать проект", True, COLORS['text'])
        surface.blit(support_text, (support_rect.centerx - support_text.get_width()//2,
                                   support_rect.centery - support_text.get_height()//2))
        
        website_text = fonts['tiny'].render(f"Сайт: {WEBSITE_LINK}", True, COLORS['text_dark'])
        surface.blit(website_text, (rect.x + 20, footer_y + 40))
    
    def draw_terminal_app(self, surface, rect, window):
        title = fonts['heading'].render("Терминал", True, COLORS['primary'])
        surface.blit(title, (rect.x + 20, rect.y + 20))
        
        term_rect = pygame.Rect(rect.x + 20, rect.y + 70, rect.width - 40, rect.height - 140)
        pygame.draw.rect(surface, (10, 10, 20), term_rect, border_radius=8)
        
        lines = [
            "$ wreezeos --version",
            "WREEZEOS Games Suite v3.2",
            "Classic Edition | 2026",
            "",
            "$ games --list",
            "Доступные игры:",
            "• Крестики-Нолики (tictactoe)",
            "• Сапёр (minesweeper)",
            "• Блокнот (notepad)",
            "• Калькулятор (calculator)",
            "",
            "$ creator --info",
            "Создатель: @wreeze23",
            "Проект для демонстрации",
            "классических программ",
            "с современным дизайном",
            "",
            "$ _"
        ]
        
        for i, line in enumerate(lines):
            color = COLORS['success'] if "Создатель" in line else COLORS['text']
            if line.startswith("$"):
                color = COLORS['primary']
                
            line_text = fonts['small'].render(line, True, color)
            surface.blit(line_text, (term_rect.x + 10, term_rect.y + 10 + i * 25))
    
    def draw_browser_app(self, surface, rect, window):
        title = fonts['heading'].render("Браузер", True, COLORS['primary'])
        surface.blit(title, (rect.x + 20, rect.y + 20))
        
        url_rect = pygame.Rect(rect.x + 20, rect.y + 70, rect.width - 40, 35)
        pygame.draw.rect(surface, COLORS['window_header'], url_rect, border_radius=8)
        
        url_text = fonts['small'].render(WEBSITE_LINK, True, COLORS['text'])
        surface.blit(url_text, (url_rect.x + 10, url_rect.centery - url_text.get_height()//2))
        
        content_rect = pygame.Rect(rect.x + 20, url_rect.bottom + 20, rect.width - 40, rect.height - url_rect.bottom - 60)
        pygame.draw.rect(surface, COLORS['window_bg'], content_rect, border_radius=8)
        
        page_lines = [
            "🌟 WREEZE23 Projects 🌟",
            "",
            "Добро пожаловать на официальную страницу!",
            "",
            "🛠️ Наши проекты:",
            "• WREEZEOS Games Suite",
            "",
            "💝 Поддержать разработку:",
            SUPPORT_LINK,
            "",
            "© 2026 WREEZE23 | Классика в современном стиле"
        ]
        
        for i, line in enumerate(page_lines):
            color = COLORS['primary'] if "WREEZE23" in line or "🌟" in line else COLORS['text_light']
            line_text = fonts['small'].render(line, True, color)
            surface.blit(line_text, (content_rect.x + 20, content_rect.y + 20 + i * 25))
    
    def update(self, dt):
        self.boot_timer += 1
        
        if self.state == "booting":
            self.boot_system()
        
        self.windows = [w for w in self.windows if w.active]
        
        # Обновление курсора
        self.cursor_timer += dt
        if self.cursor_timer >= 0.5:
            self.cursor_timer = 0
            for window in self.windows:
                if window.app_id == "notepad":
                    window.notepad.update(dt)
            
    def draw(self, surface):
        if self.state == "booting":
            self.draw_boot_screen(surface)
        elif self.state == "desktop":
            self.draw_desktop(surface)
        else:
            self.draw_desktop(surface)
            
            for window in self.windows:
                self.draw_app_window(surface, window, window.app_id)
            
    def handle_event(self, event):
        if event.type == MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
            
            if self.state == "desktop":
                for icon in self.desktop_icons:
                    if icon.check_click(pos):
                        self.create_app_window(icon.app_id)
                        self.state = "app"
                        for other in self.desktop_icons:
                            if other != icon:
                                other.selected = False
                        break
                        
            elif self.state == "app":
                for window in self.windows:
                    if window.check_close(pos):
                        window.active = False
                        if not any(w.active for w in self.windows):
                            self.state = "desktop"
                        break
                    
                    if window.app_id == "password":
                        btn_rect = pygame.Rect(window.rect.x + 20, window.rect.y + window.header_height + 130, 200, 35)
                        if btn_rect.collidepoint(pos):
                            window.password = self.password_gen.generate(16)
                    
                    elif window.app_id == "sponsors":
                        support_rect = pygame.Rect(window.rect.x + 20, window.rect.bottom - 80, 250, 30)
                        if support_rect.collidepoint(pos):
                            webbrowser.open(SUPPORT_LINK)
                    
                    elif window.app_id == "calculator":
                        # Обработка кликов по кнопкам калькулятора
                        buttons = [
                            ['7', '8', '9', '/', 'C'],
                            ['4', '5', '6', '*', '⌫'],
                            ['1', '2', '3', '-', 'M+'],
                            ['0', '.', '=', '+', 'MR']
                        ]
                        
                        btn_size = 45
                        start_x = window.rect.x + 30
                        start_y = window.rect.y + window.header_height + 140
                        
                        for row_idx, row in enumerate(buttons):
                            for col_idx, btn in enumerate(row):
                                x = start_x + col_idx * (btn_size + 10)
                                y = start_y + row_idx * (btn_size + 10)
                                
                                btn_rect = pygame.Rect(x, y, btn_size, btn_size)
                                if btn_rect.collidepoint(pos):
                                    if btn == 'C':
                                        window.calculator.clear()
                                    elif btn == '⌫':
                                        window.calculator.delete_last()
                                    elif btn == 'M+':
                                        window.calculator.memory_add()
                                    elif btn == 'MR':
                                        window.calculator.memory_recall()
                                    elif btn == '=':
                                        window.calculator.calculate()
                                    elif btn in ['+', '-', '*', '/']:
                                        window.calculator.perform_operation(btn)
                                    elif btn == '.':
                                        window.calculator.input_decimal()
                                    elif btn.isdigit():
                                        window.calculator.input_digit(btn)
                    
                    elif window.app_id == "tictactoe":
                        # Клик по игровому полю
                        board_size = 250
                        board_x = window.rect.x + (window.rect.width - board_size) // 2
                        board_y = window.rect.y + window.header_height + 110
                        
                        if board_x <= pos[0] <= board_x + board_size and board_y <= pos[1] <= board_y + board_size:
                            cell_size = board_size // 3
                            col = (pos[0] - board_x) // cell_size
                            row = (pos[1] - board_y) // cell_size
                            window.game.make_move(row, col)
                        
                        # Кнопка новой игры
                        if window.game.game_over:
                            btn_rect = pygame.Rect(window.rect.x + 20, window.rect.bottom - 50, window.rect.width - 40, 35)
                            if btn_rect.collidepoint(pos):
                                window.game.reset()
                    
                    elif window.app_id == "minesweeper":
                        cell_size = 25
                        board_width = window.game.cols * cell_size
                        board_height = window.game.rows * cell_size
                        board_x = window.rect.x + (window.rect.width - board_width) // 2
                        board_y = window.rect.y + window.header_height + 100
                        
                        if (board_x <= pos[0] <= board_x + board_width and 
                            board_y <= pos[1] <= board_y + board_height):
                            col = (pos[0] - board_x) // cell_size
                            row = (pos[1] - board_y) // cell_size
                            
                            if event.button == 1:  # ЛКМ
                                window.game.reveal(row, col)
                            elif event.button == 3:  # ПКМ
                                window.game.toggle_flag(row, col)
                        
                        # Кнопка новой игры
                        btn_rect = pygame.Rect(window.rect.x + 20, window.rect.bottom - 50, window.rect.width - 40, 35)
                        if btn_rect.collidepoint(pos):
                            window.game.reset()
                    
                    elif window.app_id == "notepad":
                        # Кнопка сохранения
                        save_rect = pygame.Rect(window.rect.x + 20, window.rect.bottom - 45, 120, 35)
                        if save_rect.collidepoint(pos):
                            window.notepad.save_note()
                        
                        # Кнопка очистки
                        clear_rect = pygame.Rect(window.rect.x + 150, window.rect.bottom - 45, 120, 35)
                        if clear_rect.collidepoint(pos):
                            window.notepad = Notepad()
        
        elif event.type == KEYDOWN:
            if event.key == K_ESCAPE:
                if self.state == "app":
                    for window in self.windows:
                        window.active = False
                    self.state = "desktop"
                    self.windows.clear()
                    
            elif event.key == K_F1:
                webbrowser.open(WEBSITE_LINK)
            
            # Обработка ввода для блокнота
            elif self.state == "app":
                for window in self.windows:
                    if window.app_id == "notepad" and window.active:
                        if event.key == K_BACKSPACE:
                            window.notepad.delete_char()
                        elif event.key == K_RETURN:
                            window.notepad.add_text('\n')
                        elif event.key == K_LEFT:
                            window.notepad.move_cursor("left")
                        elif event.key == K_RIGHT:
                            window.notepad.move_cursor("right")
                        elif len(event.unicode) > 0 and ord(event.unicode[0]) >= 32:
                            window.notepad.add_text(event.unicode)
                        break
        
        elif event.type == TEXTINPUT and self.state == "app":
            # Обработка текстового ввода для блокнота
            for window in self.windows:
                if window.app_id == "notepad" and window.active:
                    window.notepad.add_text(event.text)
                    break
        
        elif event.type == MOUSEWHEEL and self.state == "app":
            # Прокрутка для блокнота
            for window in self.windows:
                if window.app_id == "notepad" and window.active:
                    window.notepad.scroll_offset = max(0, window.notepad.scroll_offset - event.y * 20)
                    break
            
        elif event.type == QUIT:
            return "quit"
            
        return None

def main():
    app = WREEZEOSApp()
    clock = pygame.time.Clock()
    
    print("=" * 60)
    print("🎮 WREEZEOS Games Suite v3.2")
    print("Классические игры с современной графикой")
    print("=" * 60)
    print("Создатель: @wreeze23")
    print(f"Поддержать проект: {SUPPORT_LINK}")
    print("=" * 60)
    print("Доступные приложения:")
    print("• 🔐 Генератор паролей")
    print("• 📧 Генератор Email")
    print("• 👤 Генератор профилей")
    print("• 🧮 Калькулятор (исправлен!)")
    print("• 🎮 Крестики-Нолики")
    print("• 💣 Сапёр")
    print("• 📝 Блокнот")
    print("• ⭐ Спонсоры")
    print("• 💻 Терминал")
    print("• 🌐 Браузер")
    print("=" * 60)
    print("Управление:")
    print("• ESC - выход из приложения")
    print("• F1 - открыть сайт")
    print("• ЛКМ - взаимодействие")
    print("• ПКМ - флаги в Сапёре")
    print("=" * 60)
    
    running = True
    fps_display = ""
    fps_update_time = time.time()
    frame_count = 0
    
    while running:
        dt = clock.tick(60) / 1000.0
        
        for event in pygame.event.get():
            result = app.handle_event(event)
            if result == "quit" or event.type == QUIT:
                running = False
        
        app.update(dt)
        
        app.draw(screen)
        
        # Отображение FPS
        frame_count += 1
        current_time = time.time()
        if current_time - fps_update_time >= 1.0:
            fps = frame_count / (current_time - fps_update_time)
            fps_display = f"FPS: {fps:.1f}"
            frame_count = 0
            fps_update_time = current_time
        
        fps_text = fonts['tiny'].render(fps_display, True, COLORS['text_dark'])
        screen.blit(fps_text, (SCREEN_WIDTH - 70, 10))
        
        # Время работы системы
        uptime = time.time() - app.start_time
        minutes = int(uptime // 60)
        seconds = int(uptime % 60)
        uptime_text = fonts['tiny'].render(f"Uptime: {minutes:02d}:{seconds:02d}", 
                                          True, COLORS['text_dark'])
        screen.blit(uptime_text, (10, 10))
        
        # Количество окон
        windows_text = fonts['tiny'].render(f"Windows: {len(app.windows)}", 
                                           True, COLORS['text_dark'])
        screen.blit(windows_text, (120, 10))
        
        # Футер с информацией
        footer_text = fonts['tiny'].render("© 2026 @wreeze23 | WREEZEOS Games Suite v3.2 | Классика в современном стиле", 
                                          True, COLORS['text_dark'])
        screen.blit(footer_text, (SCREEN_WIDTH//2 - footer_text.get_width()//2, 
                                 SCREEN_HEIGHT - 20))
        
        pygame.display.flip()
        
    print("=" * 60)
    print("WREEZEOS Games Suite - Завершение работы...")
    print("Спасибо за игру!")
    print(f"Support: {SUPPORT_LINK}")
    print("=" * 60)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()