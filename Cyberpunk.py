
# Специально для Acode от WREEZE22

import random
import time
import os
import sys
from datetime import datetime

# ==================== ЦВЕТА И ИНТЕРФЕЙС ====================
class Colors:
    """Цвета для интерфейса игры"""
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    PURPLE = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    RESET = '\033[0m'
    BG_BLACK = '\033[40m'
    BG_RED = '\033[41m'
    BG_BLUE = '\033[44m'

class GameUI:
    """Интерфейс игры"""
    
    @staticmethod
    def clear():
        """Очистка экрана"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    @staticmethod
    def print_title(text):
        """Печать заголовка"""
        border = "═" * (len(text) + 4)
        print(f"{Colors.BG_BLUE}{Colors.BOLD}{Colors.WHITE} ╔{border}╗ {Colors.RESET}")
        print(f"{Colors.BG_BLUE}{Colors.BOLD}{Colors.WHITE} ║  {text}  ║ {Colors.RESET}")
        print(f"{Colors.BG_BLUE}{Colors.BOLD}{Colors.WHITE} ╚{border}╝ {Colors.RESET}")
        print()
    
    @staticmethod
    def print_box(text, color=Colors.CYAN):
        """Текст в рамке"""
        lines = text.split('\n')
        max_len = max(len(line) for line in lines)
        
        print(f"{color}{Colors.BOLD}┌{'─'*(max_len + 4)}┐{Colors.RESET}")
        for line in lines:
            print(f"{color}{Colors.BOLD}│{Colors.RESET}  {line}{' '*(max_len - len(line))}  {color}{Colors.BOLD}│{Colors.RESET}")
        print(f"{color}{Colors.BOLD}└{'─'*(max_len + 4)}┘{Colors.RESET}")
    
    @staticmethod
    def typewriter(text, delay=0.03, color=Colors.WHITE):
        """Эффект печатной машинки"""
        for char in text:
            print(f"{color}{char}{Colors.RESET}", end='', flush=True)
            time.sleep(delay)
        print()
    
    @staticmethod
    def progress_bar(current, total, label="", length=30):
        """Прогресс бар"""
        percent = current / total
        filled = int(length * percent)
        bar = '█' * filled + '░' * (length - filled)
        print(f"\r{label} [{bar}] {percent:.0%}", end='')
        if current == total:
            print()

# ==================== ИГРОВЫЕ КЛАССЫ ====================
class Player:
    """Класс игрока"""
    
    def __init__(self, name):
        self.name = name
        self.level = 1
        self.exp = 0
        self.hp = 100
        self.max_hp = 100
        self.energy = 50
        self.max_energy = 50
        self.credits = 500
        self.skills = {
            'hacking': 1,
            'stealth': 1,
            'combat': 1,
            'charisma': 1
        }
        self.inventory = {
            'weapons': ['Кибер-перчатка'],
            'software': ['Базовый взломщик'],
            'items': ['Энергетический батончик', 'Банковская карта']
        }
        self.missions_completed = []
        
    def show_stats(self):
        """Показать статистику"""
        GameUI.print_title(f"СТАТИСТИКА {self.name}")
        
        # Здоровье
        hp_percent = self.hp / self.max_hp
        hp_bar = '█' * int(20 * hp_percent) + '░' * (20 - int(20 * hp_percent))
        print(f"{Colors.RED}❤ ЗДОРОВЬЕ:{Colors.RESET} [{hp_bar}] {self.hp}/{self.max_hp}")
        
        # Энергия
        energy_percent = self.energy / self.max_energy
        energy_bar = '█' * int(20 * energy_percent) + '░' * (20 - int(20 * energy_percent))
        print(f"{Colors.BLUE}⚡ ЭНЕРГИЯ:{Colors.RESET} [{energy_bar}] {self.energy}/{self.max_energy}")
        
        # Уровень
        exp_needed = self.level * 100
        exp_percent = self.exp / exp_needed
        exp_bar = '█' * int(20 * exp_percent) + '░' * (20 - int(20 * exp_percent))
        print(f"{Colors.YELLOW}⭐ УРОВЕНЬ {self.level}:{Colors.RESET} [{exp_bar}] {self.exp}/{exp_needed} EXP")
        
        print(f"\n{Colors.GREEN}💰 КРЕДИТЫ:{Colors.RESET} {self.credits}")
        
        # Навыки
        print(f"\n{Colors.PURPLE}🎯 НАВЫКИ:{Colors.RESET}")
        for skill, level in self.skills.items():
            skill_name = {
                'hacking': 'ХАКИНГ',
                'stealth': 'СКРЫТНОСТЬ',
                'combat': 'БОЙ',
                'charisma': 'ХАРИЗМА'
            }[skill]
            
            bar = '█' * level + '░' * (5 - level)
            print(f"  {skill_name}: [{bar}] {level}/5")
        
        # Инвентарь
        print(f"\n{Colors.CYAN}🎒 ИНВЕНТАРЬ:{Colors.RESET}")
        for category, items in self.inventory.items():
            category_name = {
                'weapons': 'Оружие',
                'software': 'Софт',
                'items': 'Предметы'
            }[category]
            
            if items:
                print(f"  {category_name}: {', '.join(items)}")
    
    def take_damage(self, damage):
        """Получить урон"""
        self.hp = max(0, self.hp - damage)
        return self.hp <= 0
    
    def heal(self, amount):
        """Восстановить здоровье"""
        self.hp = min(self.max_hp, self.hp + amount)
    
    def use_energy(self, amount):
        """Использовать энергию"""
        if self.energy >= amount:
            self.energy -= amount
            return True
        return False
    
    def restore_energy(self, amount):
        """Восстановить энергию"""
        self.energy = min(self.max_energy, self.energy + amount)
    
    def add_exp(self, amount):
        """Добавить опыт"""
        self.exp += amount
        exp_needed = self.level * 100
        
        while self.exp >= exp_needed:
            self.level_up()
            self.exp -= exp_needed
            exp_needed = self.level * 100
    
    def level_up(self):
        """Повышение уровня"""
        self.level += 1
        self.max_hp += 20
        self.max_energy += 10
        self.hp = self.max_hp
        self.energy = self.max_energy
        
        # Выбор навыка для улучшения
        GameUI.clear()
        GameUI.print_title(f"УРОВЕНЬ ПОВЫШЕН! ТЕПЬ УРОВЕНЬ {self.level}")
        print(f"{Colors.GREEN}Выберите навык для улучшения:{Colors.RESET}")
        
        skills_list = list(self.skills.items())
        for i, (skill, level) in enumerate(skills_list, 1):
            if level < 5:
                skill_name = {
                    'hacking': 'ХАКИНГ (+1 к взлому)',
                    'stealth': 'СКРЫТНОСТЬ (+1 к уклонению)',
                    'combat': 'БОЙ (+1 к атаке)',
                    'charisma': 'ХАРИЗМА (+1 к убеждению)'
                }[skill]
                print(f"{i}. {skill_name} [{level}/5]")
        
        while True:
            try:
                choice = int(input(f"\n{Colors.YELLOW}➜ Выбор (1-4): {Colors.RESET}"))
                if 1 <= choice <= 4:
                    skill = skills_list[choice-1][0]
                    if self.skills[skill] < 5:
                        self.skills[skill] += 1
                        print(f"{Colors.GREEN}✅ Навык {skill} улучшен до {self.skills[skill]}/5!{Colors.RESET}")
                        break
                    else:
                        print(f"{Colors.RED}❌ Этот навык уже максимальный!{Colors.RESET}")
                else:
                    print(f"{Colors.RED}❌ Неверный выбор!{Colors.RESET}")
            except:
                print(f"{Colors.RED}❌ Введите число!{Colors.RESET}")

class Mission:
    """Класс миссии"""
    
    def __init__(self, id, name, description, difficulty, reward):
        self.id = id
        self.name = name
        self.description = description
        self.difficulty = difficulty  # 1-5
        self.reward = reward
        self.completed = False
    
    def start(self, player):
        """Начало миссии"""
        GameUI.clear()
        GameUI.print_title(f"МИССИЯ: {self.name}")
        GameUI.typewriter(f"\n{self.description}", 0.02, Colors.CYAN)
        
        print(f"\n{Colors.YELLOW}▸ Сложность: {'★' * self.difficulty}{'☆' * (5 - self.difficulty)}")
        print(f"▸ Награда: {self.reward} кредитов")
        print(f"▸ Требуемая энергия: {self.difficulty * 10}{Colors.RESET}")
        
        input(f"\n{Colors.GREEN}Нажмите Enter чтобы начать миссию...{Colors.RESET}")
        return self.execute(player)
    
    def execute(self, player):
        """Выполнение миссии"""
        GameUI.clear()
        
        # Проверка энергии
        energy_cost = self.difficulty * 10
        if not player.use_energy(energy_cost):
            GameUI.print_box(f"Недостаточно энергии!\nНужно: {energy_cost} | У вас: {player.energy}", Colors.RED)
            input(f"\n{Colors.YELLOW}Нажмите Enter чтобы продолжить...{Colors.RESET}")
            return False
        
        # Шансы успеха в зависимости от навыков
        success_chance = 50
        if self.id == 1:  # Хакерская атака
            success_chance += player.skills['hacking'] * 15
        elif self.id == 2:  # Кража данных
            success_chance += player.skills['stealth'] * 15
        elif self.id == 3:  # Физическое проникновение
            success_chance += player.skills['combat'] * 15
        elif self.id == 4:  # Социальная инженерия
            success_chance += player.skills['charisma'] * 15
        
        # Анимация выполнения
        print(f"\n{Colors.CYAN}Выполнение миссии...{Colors.RESET}")
        for i in range(101):
            GameUI.progress_bar(i, 100, "Прогресс: ", 40)
            time.sleep(0.02 + random.random() * 0.03)
        
        print(f"\n{Colors.YELLOW}Шанс успеха: {success_chance}%{Colors.RESET}")
        time.sleep(1)
        
        # Определение результата
        roll = random.randint(1, 100)
        success = roll <= success_chance
        
        if success:
            # Успех
            damage = random.randint(5, 15) * self.difficulty
            if not player.take_damage(damage):
                player.credits += self.reward
                player.add_exp(self.difficulty * 50)
                self.completed = True
                player.missions_completed.append(self.id)
                
                GameUI.print_box(
                    f"✅ МИССИЯ ВЫПОЛНЕНА!\n\n"
                    f"Награда: {self.reward} кредитов\n"
                    f"Получено урона: {damage}\n"
                    f"Опыт: +{self.difficulty * 50}\n"
                    f"Текущее здоровье: {player.hp}/{player.max_hp}",
                    Colors.GREEN
                )
                return True
            else:
                # Игрок умер
                GameUI.print_box(
                    f"💀 ВЫ ПОГИБЛИ!\n\n"
                    f"Вы получили {damage} урона и не выжили.\n"
                    f"Миссия провалена.",
                    Colors.RED
                )
                return False
        else:
            # Провал
            damage = random.randint(10, 20) * self.difficulty
            player.take_damage(damage)
            
            GameUI.print_box(
                f"❌ МИССИЯ ПРОВАЛЕНА!\n\n"
                f"Вы получили {damage} урона.\n"
                f"Текущее здоровье: {player.hp}/{player.max_hp}",
                Colors.RED
            )
            return False

class Shop:
    """Магазин"""
    
    items = [
        {
            'name': 'Малый аптечка',
            'type': 'heal',
            'cost': 100,
            'effect': 30,
            'description': 'Восстанавливает 30 HP'
        },
        {
            'name': 'Большая аптечка',
            'type': 'heal',
            'cost': 250,
            'effect': 70,
            'description': 'Восстанавливает 70 HP'
        },
        {
            'name': 'Энергетик',
            'type': 'energy',
            'cost': 80,
            'effect': 25,
            'description': 'Восстанавливает 25 энергии'
        },
        {
            'name': 'Протокол взлома',
            'type': 'software',
            'cost': 500,
            'effect': 'hacking',
            'description': '+1 к навыку взлома'
        },
        {
            'name': 'Кибер-меч',
            'type': 'weapon',
            'cost': 800,
            'effect': 'damage',
            'description': 'Мощное оружие ближнего боя'
        },
        {
            'name': 'Невидимый плащ',
            'type': 'gear',
            'cost': 600,
            'effect': 'stealth',
            'description': '+1 к скрытности'
        }
    ]
    
    @staticmethod
    def show(player):
        """Показать магазин"""
        GameUI.clear()
        GameUI.print_title("КИБЕР-МАГАЗИН 'НЕОНОВЫЙ ДРАКОН'")
        
        GameUI.typewriter("Добро пожаловать в самый темный магазин Нью-Хейвена...", 0.03, Colors.YELLOW)
        print(f"\n{Colors.GREEN}Ваш баланс: {player.credits} кредитов{Colors.RESET}\n")
        
        for i, item in enumerate(Shop.items, 1):
            color = Colors.GREEN if player.credits >= item['cost'] else Colors.RED
            print(f"{Colors.BOLD}{i}.{Colors.RESET} {item['name']}")
            print(f"   {item['description']}")
            print(f"   {color}Цена: {item['cost']} кредитов{Colors.RESET}\n")
        
        print(f"{Colors.YELLOW}{len(Shop.items) + 1}. Выйти из магазина{Colors.RESET}")
        
        choice = input(f"\n{Colors.CYAN}➜ Выберите товар (1-{len(Shop.items) + 1}): {Colors.RESET}")
        
        try:
            choice = int(choice)
            if 1 <= choice <= len(Shop.items):
                item = Shop.items[choice - 1]
                
                if player.credits >= item['cost']:
                    player.credits -= item['cost']
                    
                    # Применение эффекта
                    if item['type'] == 'heal':
                        player.heal(item['effect'])
                        print(f"{Colors.GREEN}✅ Использовано: {item['name']} (+{item['effect']} HP){Colors.RESET}")
                    
                    elif item['type'] == 'energy':
                        player.restore_energy(item['effect'])
                        print(f"{Colors.GREEN}✅ Использовано: {item['name']} (+{item['effect']} энергии){Colors.RESET}")
                    
                    elif item['type'] == 'software':
                        if item['effect'] == 'hacking':
                            player.skills['hacking'] = min(5, player.skills['hacking'] + 1)
                            print(f"{Colors.GREEN}✅ Установлено: {item['name']} (Хакинг +1){Colors.RESET}")
                    
                    elif item['type'] == 'weapon':
                        player.inventory['weapons'].append(item['name'])
                        print(f"{Colors.GREEN}✅ Куплено: {item['name']}{Colors.RESET}")
                    
                    elif item['type'] == 'gear':
                        if item['effect'] == 'stealth':
                            player.skills['stealth'] = min(5, player.skills['stealth'] + 1)
                            print(f"{Colors.GREEN}✅ Экипировано: {item['name']} (Скрытность +1){Colors.RESET}")
                    
                    input(f"\n{Colors.YELLOW}Нажмите Enter чтобы продолжить...{Colors.RESET}")
                else:
                    print(f"{Colors.RED}❌ Недостаточно кредитов!{Colors.RESET}")
                    time.sleep(1.5)
            
            elif choice == len(Shop.items) + 1:
                return
        
        except ValueError:
            print(f"{Colors.RED}❌ Неверный выбор!{Colors.RESET}")
            time.sleep(1)

# ==================== ИГРОВЫЕ ФУНКЦИИ ====================
class Game:
    """Основной класс игры"""
    
    def __init__(self):
        self.player = None
        self.missions = self.create_missions()
        self.game_active = True
        
    def create_missions(self):
        """Создание миссий"""
        missions = [
            Mission(1, "Взлом банка 'Меркурий'", 
                   "Корпорация 'Новатек' поручила взломать серверы банка 'Меркурий'.\nНужно украсть финансовые данные конкурентов.", 
                   2, 300),
            
            Mission(2, "Кража чертежей 'Омега'",
                   "Военная лаборатория разработала новое оружие.\nВаша задача - проникнуть в охраняемое здание и скачать чертежи.",
                   3, 500),
            
            Mission(3, "Ликвидация кибер-охранника",
                   "Торговый центр 'Неоновая долина' установил новый ИИ-охранник.\nУничтожьте его ядро доступа.",
                   4, 750),
            
            Mission(4, "Обман системы голосования",
                   "Политическая партия 'Новый порядок' нанимает вас\nдля взлома системы электронного голосования.",
                   5, 1000),
            
            Mission(5, "Спасение хакера 'Призрак'",
                   "Ваш наставник 'Призрак' попал в плен к корпорации 'Кибердайн'.\nСпасите его из подземного бункера.",
                   5, 1500)
        ]
        return missions
    
    def create_player(self):
        """Создание персонажа"""
        GameUI.clear()
        GameUI.print_title("СОЗДАНИЕ ПЕРСОНАЖА")
        
        GameUI.typewriter("2077 год. Нью-Хейвен, мегаполис будущего...", 0.03, Colors.CYAN)
        GameUI.typewriter("Киберпреступность процветает, а корпорации правят миром.", 0.03, Colors.CYAN)
        GameUI.typewriter("Вы - начинающий хакер, пытающийся выжить в этом жестоком мире.", 0.04, Colors.CYAN)
        
        print(f"\n{Colors.GREEN}Введите имя вашего персонажа:{Colors.RESET}")
        name = input(f"{Colors.YELLOW}➜ Имя: {Colors.RESET}")
        
        self.player = Player(name)
        
        GameUI.clear()
        GameUI.print_title("ВЫБОР СПЕЦИАЛИЗАЦИИ")
        GameUI.typewriter("Выберите свою начальную специализацию:", 0.03, Colors.YELLOW)
        
        specializations = [
            ("Кибер-хакер", "Мастер взлома и программирования", {'hacking': 3}),
            ("Теневой агент", "Эксперт по скрытности и проникновению", {'stealth': 3}),
            ("Боевой хакер", "Специалист по кибер-бою и защите", {'combat': 3}),
            ("Социальный инженер", "Мастер манипуляции и обмана", {'charisma': 3})
        ]
        
        for i, (name, desc, skills) in enumerate(specializations, 1):
            print(f"\n{Colors.BOLD}{i}. {name}{Colors.RESET}")
            print(f"   {desc}")
        
        while True:
            try:
                choice = int(input(f"\n{Colors.CYAN}➜ Выбор (1-4): {Colors.RESET}"))
                if 1 <= choice <= 4:
                    spec = specializations[choice - 1]
                    for skill, value in spec[2].items():
                        self.player.skills[skill] = value
                    
                    GameUI.print_box(
                        f"✅ Вы выбрали: {spec[0]}\n{spec[1]}",
                        Colors.GREEN
                    )
                    break
                else:
                    print(f"{Colors.RED}❌ Неверный выбор!{Colors.RESET}")
            except:
                print(f"{Colors.RED}❌ Введите число!{Colors.RESET}")
        
        input(f"\n{Colors.YELLOW}Нажмите Enter чтобы начать игру...{Colors.RESET}")
    
    def main_menu(self):
        """Главное меню игры"""
        while self.game_active:
            GameUI.clear()
            GameUI.print_title(f"КИБЕРПОБЕГ | {self.player.name}")
            
            # Статус
            hp_percent = self.player.hp / self.player.max_hp
            hp_bar = '█' * int(10 * hp_percent) + '░' * (10 - int(10 * hp_percent))
            
            energy_percent = self.player.energy / self.player.max_energy
            energy_bar = '█' * int(10 * energy_percent) + '░' * (10 - int(10 * energy_percent))
            
            print(f"{Colors.RED}❤ {hp_bar} {self.player.hp}/{self.player.max_hp}  ", end='')
            print(f"{Colors.BLUE}⚡ {energy_bar} {self.player.energy}/{self.player.max_energy}{Colors.RESET}")
            print(f"{Colors.YELLOW}⭐ Ур.{self.player.level}  {Colors.GREEN}💰 {self.player.credits} кредитов{Colors.RESET}")
            
            print(f"\n{Colors.CYAN}{Colors.BOLD}ОСНОВНОЕ МЕНЮ:{Colors.RESET}")
            print(f"  1. {Colors.GREEN}🎯 Доска заданий{Colors.RESET}")
            print(f"  2. {Colors.BLUE}🛒 Посетить магазин{Colors.RESET}")
            print(f"  3. {Colors.PURPLE}📊 Показать статистику{Colors.RESET}")
            print(f"  4. {Colors.YELLOW}💤 Отдохнуть (восстановить HP/энергию){Colors.RESET}")
            print(f"  5. {Colors.RED}🚪 Сохранить и выйти{Colors.RESET}")
            
            # Случайное событие
            if random.random() < 0.2:
                print(f"\n{Colors.YELLOW}⚠️  На улице слышны сирены... возможно, стоит поторопиться.{Colors.RESET}")
            
            choice = input(f"\n{Colors.CYAN}➜ Выберите действие (1-5): {Colors.RESET}")
            
            if choice == '1':
                self.mission_board()
            elif choice == '2':
                Shop.show(self.player)
            elif choice == '3':
                self.player.show_stats()
                input(f"\n{Colors.YELLOW}Нажмите Enter чтобы продолжить...{Colors.RESET}")
            elif choice == '4':
                self.rest()
            elif choice == '5':
                self.save_and_exit()
            else:
                print(f"{Colors.RED}❌ Неверный выбор!{Colors.RESET}")
                time.sleep(1)
    
    def mission_board(self):
        """Доска заданий"""
        GameUI.clear()
        GameUI.print_title("ДОСКА ЗАДАНИЙ НЬЮ-ХЕЙВЕНА")
        
        GameUI.typewriter("Здесь собираются все кибер-преступники города...", 0.03, Colors.YELLOW)
        print(f"\n{Colors.CYAN}Доступные миссии:{Colors.RESET}\n")
        
        for i, mission in enumerate(self.missions, 1):
            if not mission.completed:
                status = f"{Colors.GREEN}[ДОСТУПНО]{Colors.RESET}"
            else:
                status = f"{Colors.YELLOW}[ВЫПОЛНЕНО]{Colors.RESET}"
            
            print(f"{Colors.BOLD}{i}.{Colors.RESET} {mission.name} {status}")
            print(f"   Сложность: {'★' * mission.difficulty}{'☆' * (5 - mission.difficulty)}")
            print(f"   Награда: {mission.reward} кредитов\n")
        
        print(f"{Colors.YELLOW}{len(self.missions) + 1}. Назад в главное меню{Colors.RESET}")
        
        try:
            choice = int(input(f"\n{Colors.CYAN}➜ Выберите миссию (1-{len(self.missions) + 1}): {Colors.RESET}"))
            
            if 1 <= choice <= len(self.missions):
                mission = self.missions[choice - 1]
                
                if mission.completed:
                    print(f"{Colors.YELLOW}⚠️  Эта миссия уже выполнена!{Colors.RESET}")
                    time.sleep(1.5)
                else:
                    result = mission.start(self.player)
                    
                    # Проверка на смерть
                    if result is False and self.player.hp <= 0:
                        self.game_over()
                        return
                    
                    time.sleep(2)
            
            elif choice == len(self.missions) + 1:
                return
        
        except ValueError:
            print(f"{Colors.RED}❌ Неверный выбор!{Colors.RESET}")
            time.sleep(1.5)
    
    def rest(self):
        """Отдых для восстановления"""
        GameUI.clear()
        GameUI.print_title("ОТДЫХ В УБЕЖИЩЕ")
        
        GameUI.typewriter("Вы возвращаетесь в своё секретное убежище...", 0.03, Colors.CYAN)
        GameUI.typewriter("Здесь можно восстановить силы перед следующей миссией.", 0.03, Colors.CYAN)
        
        heal_amount = min(50, self.player.max_hp - self.player.hp)
        energy_amount = min(30, self.player.max_energy - self.player.energy)
        
        self.player.heal(heal_amount)
        self.player.restore_energy(energy_amount)
        
        GameUI.print_box(
            f"✅ Вы хорошо отдохнули!\n\n"
            f"Восстановлено:\n"
            f"• Здоровье: +{heal_amount}\n"
            f"• Энергия: +{energy_amount}\n\n"
            f"Текущее состояние:\n"
            f"• Здоровье: {self.player.hp}/{self.player.max_hp}\n"
            f"• Энергия: {self.player.energy}/{self.player.max_energy}",
            Colors.GREEN
        )
        
        # Случайное событие во время отдыха
        if random.random() < 0.3:
            events = [
                ("Вы нашли забытые кредиты!", random.randint(50, 200)),
                ("Вы улучшили своё оборудование!", "хакинг" if random.random() > 0.5 else "скрытность"),
                ("Вы получили ценный совет от наставника!", "+50 опыта")
            ]
            
            event = random.choice(events)
            
            print(f"\n{Colors.YELLOW}✨ СЛУЧАЙНОЕ СОБЫТИЕ:{Colors.RESET}")
            print(f"   {event[0]}")
            
            if isinstance(event[1], int):
                self.player.credits += event[1]
                print(f"   {Colors.GREEN}+{event[1]} кредитов{Colors.RESET}")
            elif event[1] in ['хакинг', 'скрытность']:
                skill = 'hacking' if event[1] == 'хакинг' else 'stealth'
                if self.player.skills[skill] < 5:
                    self.player.skills[skill] += 1
                    print(f"   {Colors.GREEN}+1 к навыку {event[1]}{Colors.RESET}")
            else:
                self.player.add_exp(50)
                print(f"   {Colors.GREEN}+50 опыта{Colors.RESET}")
        
        input(f"\n{Colors.YELLOW}Нажмите Enter чтобы продолжить...{Colors.RESET}")
    
    def game_over(self):
        """Конец игры"""
        GameUI.clear()
        GameUI.print_title("ИГРА ОКОНЧЕНА")
        
        GameUI.typewriter("Тьма смыкается над вами...", 0.05, Colors.RED)
        GameUI.typewriter("Последние воспоминания проносятся перед глазами.", 0.05, Colors.RED)
        time.sleep(1)
        
        GameUI.print_box(
            f"💀 ВЫ ПОГИБЛИ В БЕЗЖАЛОСТНОМ МИРЕ КИБЕРПАНКА\n\n"
            f"Достижения:\n"
            f"• Уровень: {self.player.level}\n"
            f"• Выполнено миссий: {len(self.player.missions_completed)}\n"
            f"• Накоплено кредитов: {self.player.credits}\n"
            f"• Максимальный навык: {max(self.player.skills.values())}/5",
            Colors.RED
        )
        
        print(f"\n{Colors.YELLOW}Хотите начать заново? (да/нет){Colors.RESET}")
        choice = input(f"{Colors.CYAN}➜ Ваш выбор: {Colors.RESET}")
        
        if choice.lower() == 'да':
            self.__init__()
            self.start()
        else:
            self.game_active = False
    
    def save_and_exit(self):
        """Сохранение и выход"""
        GameUI.clear()
        GameUI.print_title("СОХРАНЕНИЕ ИГРЫ")
        
        # Создаем имя файла сохранения
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"cyberescape_save_{timestamp}.txt"
        
        # Сохраняем данные
        save_data = f"""
=== СОХРАНЕНИЕ КИБЕРПОБЕГ ===
Персонаж: {self.player.name}
Уровень: {self.player.level}
Опыт: {self.player.exp}/{self.player.level * 100}
Кредиты: {self.player.credits}
Здоровье: {self.player.hp}/{self.player.max_hp}
Энергия: {self.player.energy}/{self.player.max_energy}

Навыки:
- Хакинг: {self.player.skills['hacking']}/5
- Скрытность: {self.player.skills['stealth']}/5
- Бой: {self.player.skills['combat']}/5
- Харизма: {self.player.skills['charisma']}/5

Выполненные миссии: {len(self.player.missions_completed)}
Дата сохранения: {datetime.now().strftime("%d.%m.%Y %H:%M:%S")}
"""
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(save_data)
            
            GameUI.print_box(
                f"✅ Игра сохранена!\n\n"
                f"Файл: {filename}\n"
                f"Чтобы продолжить, запустите игру снова\n"
                f"и выберите 'Загрузить игру'",
                Colors.GREEN
            )
        except:
            GameUI.print_box(
                "❌ Не удалось сохранить игру!\n"
                "Прогресс будет потерян.",
                Colors.RED
            )
        
        input(f"\n{Colors.YELLOW}Нажмите Enter чтобы выйти...{Colors.RESET}")
        self.game_active = False
    
    def start(self):
        """Запуск игры"""
        GameUI.clear()
        
        # Интро игры
        GameUI.print_title("КИБЕРПОБЕГ")
        print()
        
        GameUI.typewriter("2077 год. Нью-Хейвен...", 0.05, Colors.CYAN)
        time.sleep(0.5)
        GameUI.typewriter("Город неоновых огней и цифровых кошмаров.", 0.05, Colors.CYAN)
        time.sleep(0.5)
        GameUI.typewriter("Корпорации правят миром.", 0.05, Colors.CYAN)
        time.sleep(0.5)
        GameUI.typewriter("Информация - валюта.", 0.05, Colors.CYAN)
        time.sleep(0.5)
        GameUI.typewriter("А хакеры - короли теневого рынка.", 0.05, Colors.CYAN)
        time.sleep(1)
        
        print(f"\n{Colors.YELLOW}{'='*50}{Colors.RESET}")
        print(f"{Colors.GREEN}{Colors.BOLD}          НАЖМИТЕ ENTER ЧТОБЫ НАЧАТЬ          {Colors.RESET}")
        print(f"{Colors.YELLOW}{'='*50}{Colors.RESET}")
        input()
        
        # Меню загрузки/новой игры
        while True:
            GameUI.clear()
            GameUI.print_title("ГЛАВНОЕ МЕНЮ")
            
            print(f"{Colors.CYAN}1. {Colors.GREEN}🎮 Новая игра{Colors.RESET}")
            print(f"{Colors.CYAN}2. {Colors.BLUE}📂 Загрузить игру{Colors.RESET}")
            print(f"{Colors.CYAN}3. {Colors.YELLOW}❓ Об игре{Colors.RESET}")
            print(f"{Colors.CYAN}4. {Colors.RED}🚪 Выход{Colors.RESET}")
            
            choice = input(f"\n{Colors.YELLOW}➜ Выберите действие (1-4): {Colors.RESET}")
            
            if choice == '1':
                self.create_player()
                self.main_menu()
                break
            elif choice == '2':
                self.load_game()
                if self.player:
                    self.main_menu()
                    break
            elif choice == '3':
                self.show_about()
            elif choice == '4':
                print(f"\n{Colors.GREEN}👋 До свидания!{Colors.RESET}")
                time.sleep(1)
                break
            else:
                print(f"{Colors.RED}❌ Неверный выбор!{Colors.RESET}")
                time.sleep(1)
    
    def load_game(self):
        """Загрузка игры"""
        GameUI.clear()
        GameUI.print_title("ЗАГРУЗКА ИГРЫ")
        
        print(f"{Colors.YELLOW}В разработке...{Colors.RESET}")
        print(f"\n{Colors.CYAN}Создайте нового персонажа!{Colors.RESET}")
        time.sleep(2)
    
    def show_about(self):
        """Информация об игре"""
        GameUI.clear()
        GameUI.print_title("ОБ ИГРЕ 'КИБЕРПОБЕГ'")
        
        about_text = f"""
{Colors.CYAN}КИБЕРПОБЕГ - текстовая RPG в стиле киберпанк{Colors.RESET}

{Colors.YELLOW}🎮 ГЕЙМПЛЕЙ:{Colors.RESET}
• Выполняйте опасные миссии в городе Нью-Хейвен
• Развивайте навыки персонажа (Хакинг, Скрытность, Бой, Харизма)
• Покупайте оборудование в кибер-магазине
• Избегайте смерти в жестоком мире будущего

{Colors.GREEN}⚙️ УПРАВЛЕНИЕ:{Colors.RESET}
• Используйте цифры для выбора действий
• Следите за здоровьем и энергией
• Отдыхайте для восстановления сил

{Colors.PURPLE}🎯 ЦЕЛЬ ИГРЫ:{Colors.RESET}
• Достигните максимального уровня
• Выполните все миссии
• Станьте легендой киберпространства

{Colors.BLUE}👨‍💻 АВТОР:{Colors.RESET} WREEZE23
{Colors.BLUE}📱 ПЛАТФОРМА:{Colors.RESET} Acode / Python 3.x
"""
        
        print(about_text)
        input(f"\n{Colors.YELLOW}Нажмите Enter чтобы вернуться...{Colors.RESET}")

# ==================== ЗАПУСК ИГРЫ ====================
def main():
    """Основная функция"""
    try:
        game = Game()
        game.start()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.RED}Игра прервана пользователем.{Colors.RESET}")
    except Exception as e:
        print(f"\n{Colors.RED}Произошла ошибка: {e}{Colors.RESET}")
        print(f"{Colors.YELLOW}Попробуйте перезапустить игру.{Colors.RESET}")

if __name__ == "__main__":
    main()