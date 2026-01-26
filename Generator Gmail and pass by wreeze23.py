# ГЕНЕРАТОР EMAIL И ПАРОЛЕЙ ОТ WREEZE22
import random
import string
import json
import os
from datetime import datetime
import hashlib

class CredentialsGenerator:
    def __init__(self):
        self.email_domains = [
            'gmail.com', 'yahoo.com', 'outlook.com', 'hotmail.com',
            'mail.ru', 'yandex.ru', 'rambler.ru', 'icloud.com',
            'protonmail.com', 'zoho.com'
        ]
        
        self.first_names = [
            'alex', 'anna', 'mikhail', 'ekaterina', 'dmitry', 'olga',
            'ivan', 'maria', 'sergey', 'natalia', 'andrey', 'tatyana',
            'maxim', 'elena', 'artem', 'irina', 'vladimir', 'svetlana',
            'pavel', 'yulia'
        ]
        
        self.last_names = [
            'ivanov', 'petrov', 'sidorov', 'smirnov', 'kuznetsov',
            'popov', 'vasiliev', 'novikov', 'fedotov', 'mikhailov',
            'morozov', 'volkov', 'alekseev', 'lebedeva', 'sokolova',
            'kuzmina', 'orlova', 'egorova', 'nikolaeva', 'pavlova'
        ]
        
        self.generated_data = []
        self.stats = {'emails': 0, 'passwords': 0}
    
    def generate_email(self, style='random', custom_name=None):
        """Генерация email-адреса"""
        styles = {
            'random': self._random_email,
            'name_based': self._name_based_email,
            'company': self._company_email,
            'custom': lambda: self._custom_email(custom_name)
        }
        
        style_func = styles.get(style, self._random_email)
        email = style_func()
        self.stats['emails'] += 1
        return email
    
    def _random_email(self):
        """Случайный email"""
        patterns = [
            lambda: f"{random.choice(string.ascii_lowercase)}{random.randint(100, 999)}",
            lambda: f"user{random.randint(1000, 9999)}",
            lambda: f"{random.choice(self.first_names)}{random.randint(1, 99)}",
            lambda: ''.join(random.choices(string.ascii_lowercase, k=random.randint(5, 10))),
            lambda: f"{random.choice(self.first_names)}.{random.choice(self.last_names)}"
        ]
        
        username = random.choice(patterns)()
        domain = random.choice(self.email_domains)
        return f"{username}@{domain}"
    
    def _name_based_email(self):
        """Email на основе имени"""
        first = random.choice(self.first_names)
        last = random.choice(self.last_names)
        separators = ['.', '_', '-', '']
        
        pattern = random.choice([
            f"{first}{random.choice(separators)}{last}",
            f"{first[0]}{random.choice(separators)}{last}",
            f"{first}{random.choice(separators)}{last}{random.randint(1, 99)}",
            f"{last}{random.choice(separators)}{first}",
        ])
        
        domain = random.choice(self.email_domains)
        return f"{pattern}@{domain}"
    
    def _company_email(self):
        """Email в стиле компании"""
        company_words = [
            'tech', 'soft', 'global', 'smart', 'digital', 'cloud',
            'net', 'web', 'sys', 'data', 'secure', 'innov'
        ]
        
        company_name = ''.join(random.choices(company_words, k=random.randint(1, 2)))
        domains = ['com', 'org', 'net', 'io', 'tech', 'ai']
        
        username_patterns = [
            lambda: f"{random.choice(self.first_names)}.{random.choice(self.last_names)}",
            lambda: f"{random.choice(string.ascii_lowercase)}{random.choice(self.last_names)}",
            lambda: f"admin{random.randint(1, 9)}",
            lambda: f"support{random.randint(10, 99)}"
        ]
        
        username = random.choice(username_patterns)()
        domain = f"{company_name}.{random.choice(domains)}"
        return f"{username}@{domain}"
    
    def _custom_email(self, custom_name):
        """Email с пользовательским именем"""
        if not custom_name:
            custom_name = ''.join(random.choices(string.ascii_lowercase, k=8))
        
        domain = random.choice(self.email_domains)
        return f"{custom_name}@{domain}"
    
    def generate_password(self, length=12, complexity='medium'):
        """Генерация пароля"""
        complexity_levels = {
            'low': self._generate_low_password,
            'medium': self._generate_medium_password,
            'high': self._generate_high_password,
            'custom': lambda: self._generate_custom_password(length)
        }
        
        password_func = complexity_levels.get(complexity, self._generate_medium_password)
        password = password_func()
        self.stats['passwords'] += 1
        return password
    
    def _generate_low_password(self, length=8):
        """Простой пароль (только буквы)"""
        characters = string.ascii_letters
        return ''.join(random.choices(characters, k=length))
    
    def _generate_medium_password(self, length=12):
        """Средний пароль (буквы + цифры)"""
        characters = string.ascii_letters + string.digits
        password = []
        
      
        password.append(random.choice(string.digits))
        password.append(random.choice(string.ascii_uppercase))
        password.append(random.choice(string.ascii_lowercase))
        
        
        password.extend(random.choices(characters, k=length-3))
        random.shuffle(password)
        
        return ''.join(password)
    
    def _generate_high_password(self, length=16):
        """Сложный пароль (буквы + цифры + спецсимволы)"""
        special_chars = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        characters = string.ascii_letters + string.digits + special_chars
        
        password = []
        
      
        password.append(random.choice(string.ascii_uppercase))
        password.append(random.choice(string.ascii_lowercase))
        password.append(random.choice(string.digits))
        password.append(random.choice(special_chars))
        
        
        password.extend(random.choices(characters, k=length-4))
        random.shuffle(password)
        
        return ''.join(password)
    
    def _generate_custom_password(self, length):
        """Пароль с пользовательской длиной"""
        if length < 4:
            length = 8
        
        return self._generate_high_password(length)
    
    def generate_credentials_set(self, count=10, password_complexity='medium'):
        """Генерация набора email + пароль"""
        credentials = []
        
        for i in range(count):
            email = self.generate_email(style=random.choice(['random', 'name_based']))
            password = self.generate_password(complexity=password_complexity)
            
            credentials.append({
                'id': i + 1,
                'email': email,
                'password': password,
                'strength': self._password_strength(password),
                'hash': hashlib.md5(password.encode()).hexdigest()[:8]
            })
        
        self.generated_data.extend(credentials)
        return credentials
    
    def _password_strength(self, password):
        """Оценка сложности пароля"""
        score = 0
        
        if len(password) >= 8:
            score += 1
        if len(password) >= 12:
            score += 1
        if len(password) >= 16:
            score += 1
        
        if any(c.isupper() for c in password):
            score += 1
        if any(c.islower() for c in password):
            score += 1
        if any(c.isdigit() for c in password):
            score += 1
        if any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password):
            score += 1
        
        if score >= 6:
            return "Очень сильный"
        elif score >= 4:
            return "Сильный"
        elif score >= 3:
            return "Средний"
        else:
            return "Слабый"
    
    def save_to_file(self, filename=None, format='txt'):
        """Сохранение данных в файл"""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"credentials_{timestamp}"
        
        if format == 'json':
            filename += '.json'
            data_to_save = {
                'metadata': {
                    'generated_at': datetime.now().isoformat(),
                    'total_credentials': len(self.generated_data),
                    'stats': self.stats
                },
                'credentials': self.generated_data
            }
            
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data_to_save, f, ensure_ascii=False, indent=2)
        
        elif format == 'txt':
            filename += '.txt'
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("=" * 60 + "\n")
                f.write("СГЕНЕРИРОВАННЫЕ УЧЕТНЫЕ ДАННЫЕ\n")
                f.write(f"Дата: {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}\n")
                f.write(f"Всего записей: {len(self.generated_data)}\n")
                f.write("=" * 60 + "\n\n")
                
                for cred in self.generated_data:
                    f.write(f"ID: {cred['id']}\n")
                    f.write(f"Email: {cred['email']}\n")
                    f.write(f"Пароль: {cred['password']}\n")
                    f.write(f"Сложность: {cred['strength']}\n")
                    f.write(f"Хэш (MD5): {cred['hash']}\n")
                    f.write("-" * 40 + "\n")
        
        elif format == 'csv':
            filename += '.csv'
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("ID,Email,Password,Strength,Hash\n")
                for cred in self.generated_data:
                    f.write(f"{cred['id']},{cred['email']},{cred['password']},{cred['strength']},{cred['hash']}\n")
        
        print(f"✅ Данные сохранены в файл: {filename}")
        return filename
    
    def display_stats(self):
        """Отображение статистики"""
        print("\n" + "=" * 60)
        print("СТАТИСТИКА ГЕНЕРАЦИИ")
        print("=" * 60)
        print(f"• Сгенерировано email: {self.stats['emails']}")
        print(f"• Сгенерировано паролей: {self.stats['passwords']}")
        print(f"• Всего записей: {len(self.generated_data)}")
        
        if self.generated_data:
            strengths = {}
            for cred in self.generated_data:
                strength = cred['strength']
                strengths[strength] = strengths.get(strength, 0) + 1
            
            print("\n📊 Распределение сложности паролей:")
            for strength, count in strengths.items():
                percentage = (count / len(self.generated_data)) * 100
                print(f"  {strength}: {count} ({percentage:.1f}%)")
        
        print("=" * 60)

def main_menu():
    """Главное меню программы"""
    generator = CredentialsGenerator()
    
    while True:
        print("\n" + "=" * 60)
        print("🎲  ГЕНЕРАТОР EMAIL И ПАРОЛЕЙ ОТ WREEZE22")
        print("=" * 60)
        print("1. 📧 Сгенерировать email")
        print("2. 🔑 Сгенерировать пароль")
        print("3. 👥 Сгенерировать набор email + пароль")
        print("4. 💾 Сохранить данные в файл")
        print("5. 📊 Показать статистику")
        print("6. 🧹 Очистить данные")
        print("7. 🚪 Выйти")
        print("=" * 60)
        
        choice = input("Выберите действие (1-7): ")
        
        if choice == '1':
            print("\n📧 ГЕНЕРАЦИЯ EMAIL")
            print("Выберите стиль:")
            print("1. Случайный")
            print("2. На основе имени")
            print("3. В стиле компании")
            print("4. Своё имя")
            
            style_choice = input("Ваш выбор (1-4): ")
            
            styles_map = {'1': 'random', '2': 'name_based', '3': 'company', '4': 'custom'}
            style = styles_map.get(style_choice, 'random')
            
            custom_name = None
            if style == 'custom':
                custom_name = input("Введите имя для email: ")
            
            count = int(input("Сколько email сгенерировать? (1-100): ") or "5")
            count = max(1, min(count, 100))
            
            print("\n" + "-" * 40)
            print("СГЕНЕРИРОВАННЫЕ EMAIL:")
            print("-" * 40)
            
            for i in range(count):
                email = generator.generate_email(style, custom_name)
                print(f"{i+1}. {email}")
            
            input("\nНажмите Enter для продолжения...")
        
        elif choice == '2':
            print("\n🔑 ГЕНЕРАЦИЯ ПАРОЛЯ")
            print("Выберите сложность:")
            print("1. Низкая (только буквы)")
            print("2. Средняя (буквы + цифры)")
            print("3. Высокая (буквы + цифры + спецсимволы)")
            print("4. Настроить вручную")
            
            complexity_choice = input("Ваш выбор (1-4): ")
            
            complexities_map = {'1': 'low', '2': 'medium', '3': 'high', '4': 'custom'}
            complexity = complexities_map.get(complexity_choice, 'medium')
            
            if complexity == 'custom':
                length = int(input("Длина пароля (8-32): ") or "12")
                length = max(8, min(length, 32))
                password = generator.generate_password(length, 'custom')
            else:
                password = generator.generate_password(complexity=complexity)
            
            strength = generator._password_strength(password)
            
            print("\n" + "-" * 40)
            print("СГЕНЕРИРОВАННЫЙ ПАРОЛЬ:")
            print("-" * 40)
            print(f"Пароль: {password}")
            print(f"Длина: {len(password)} символов")
            print(f"Сложность: {strength}")
            print("-" * 40)
            
            
            print("\nЕщё варианты:")
            for i in range(3):
                alt_password = generator.generate_password(complexity=complexity)
                print(f"{i+1}. {alt_password}")
            
            input("\nНажмите Enter для продолжения...")
        
        elif choice == '3':
            print("\n👥 ГЕНЕРАЦИЯ НАБОРА ДАННЫХ")
            
            count = int(input("Сколько наборов сгенерировать? (1-1000): ") or "10")
            count = max(1, min(count, 1000))
            
            print("Сложность паролей:")
            print("1. Низкая")
            print("2. Средняя")
            print("3. Высокая")
            complexity_choice = input("Ваш выбор (1-3): ")
            complexity_map = {'1': 'low', '2': 'medium', '3': 'high'}
            complexity = complexity_map.get(complexity_choice, 'medium')
            
            print(f"\nГенерация {count} наборов...")
            credentials = generator.generate_credentials_set(count, complexity)
            
            print("\n" + "=" * 60)
            print(f"СГЕНЕРИРОВАНО {len(credentials)} НАБОРОВ:")
            print("=" * 60)
            
            
            for i, cred in enumerate(credentials[:10], 1):
                print(f"{cred['id']}. Email: {cred['email']}")
                print(f"   Пароль: {cred['password']} [{cred['strength']}]")
                print()
            
            if count > 10:
                print(f"... и ещё {count - 10} наборов")
            
            input("\nНажмите Enter для продолжения...")
        
        elif choice == '4':
            if not generator.generated_data:
                print("\n⚠️ Нет данных для сохранения!")
                input("Нажмите Enter для продолжения...")
                continue
            
            print("\n💾 СОХРАНЕНИЕ ДАННЫХ")
            print("Выберите формат:")
            print("1. Текстовый файл (.txt)")
            print("2. JSON файл (.json)")
            print("3. CSV файл (.csv)")
            
            format_choice = input("Ваш выбор (1-3): ")
            formats_map = {'1': 'txt', '2': 'json', '3': 'csv'}
            file_format = formats_map.get(format_choice, 'txt')
            
            filename = input(f"Имя файла (без расширения): ") or None
            
            saved_file = generator.save_to_file(filename, file_format)
            print(f"✅ Файл сохранён: {saved_file}")
            
            input("\nНажмите Enter для продолжения...")
        
        elif choice == '5':
            generator.display_stats()
            input("\nНажмите Enter для продолжения...")
        
        elif choice == '6':
            confirm = input("\n⚠️ Удалить все сгенерированные данные? (да/нет): ")
            if confirm.lower() == 'да':
                generator.generated_data.clear()
                generator.stats = {'emails': 0, 'passwords': 0}
                print("✅ Данные очищены!")
            input("\nНажмите Enter для продолжения...")
        
        elif choice == '7':
            if generator.generated_data:
                save_before_exit = input("\n💾 Сохранить данные перед выходом? (да/нет): ")
                if save_before_exit.lower() == 'да':
                    generator.save_to_file(format='txt')
            
            print("\n👋 До свидания!")
            break
        
        else:
            print("\n⚠️ Неверный выбор!")


if __name__ == "__main__":
    main_menu()