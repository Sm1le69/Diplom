import time
import math
from datetime import datetime


class PracticeSession:
    """Управление сессией практики"""
    
    def __init__(self, group, surname, selected_noises):
        """
        Инициализация сессии практики
        
        Args:
            group: номер учебной группы (6 цифр)
            surname: фамилия студента
            selected_noises: список выбранных помех
        """
        self.group = group
        self.surname = surname
        self.selected_noises = selected_noises
        
        self.start_time = None
        self.end_time = None
        self.user_measurements = []  # Измерения пользователя
        self.targets = []  # Реальные цели
        
        self.is_active = False
    
    def start(self, targets):
        """Начало сессии"""
        self.start_time = time.time()
        self.targets = targets
        self.is_active = True
        self.user_measurements = []
    
    def add_measurement(self, target_id, x, y, azimuth, range_km, height_km, angle):
        """Добавление измерения пользователя"""
        measurement = {
            'target_id': target_id,
            'x': x,
            'y': y,
            'azimuth': azimuth,
            'range': range_km,
            'height': height_km,
            'angle': angle,
            'time': time.time() - self.start_time if self.start_time else 0
        }
        self.user_measurements.append(measurement)
    
    def finish(self):
        """Завершение сессии"""
        self.end_time = time.time()
        self.is_active = False
    
    def get_duration(self):
        """Получение длительности сессии в секундах"""
        if self.start_time and self.end_time:
            return self.end_time - self.start_time
        elif self.start_time:
            return time.time() - self.start_time
        return 0
    
    def get_duration_formatted(self):
        """Получение отформатированного времени"""
        duration = self.get_duration()
        minutes = int(duration // 60)
        seconds = int(duration % 60)
        return f"{minutes:02d}:{seconds:02d}"
    
    def calculate_grade(self):
        """Расчёт оценки за выполнение"""
        if not self.targets or not self.user_measurements:
            return 0
        
        total_score = 0
        max_score_per_target = 10
        
        # Сопоставление измерений с целями
        for target in self.targets:
            # Поиск измерения для этой цели (по ID или ближайшему)
            measurement = None
            min_distance = float('inf')
            
            for meas in self.user_measurements:
                if meas.get('target_id') == target['id']:
                    measurement = meas
                    break
                # Если ID не совпадает, ищем ближайшее измерение
                distance = math.sqrt(
                    (meas['x'] - target['x'])**2 + (meas['y'] - target['y'])**2
                )
                if distance < min_distance:
                    min_distance = distance
                    measurement = meas
            
            if measurement:
                # Расчёт точности
                x_error = abs(measurement['x'] - target['x'])
                y_error = abs(measurement['y'] - target['y'])
                
                # Максимальная ошибка для оценки 10
                max_error = 1.0  # 1 единица сетки
                
                # Линейная оценка от 10 до 0
                error = math.sqrt(x_error**2 + y_error**2)
                if error <= max_error:
                    score = max_score_per_target
                else:
                    # Пропорциональное уменьшение оценки
                    score = max(0, max_score_per_target * (1 - error / (max_error * 3)))
                
                total_score += score
        
        return round(total_score, 1)
    
    def get_results(self):
        """Получение результатов сессии"""
        return {
            'group': self.group,
            'surname': self.surname,
            'time': self.get_duration_formatted(),
            'grade': self.calculate_grade(),
            'targets': self.targets,
            'measurements': self.user_measurements,
            'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }

