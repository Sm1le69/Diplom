import random
import math


class TargetGenerator:
    """Генератор целей для практики"""
    
    def __init__(self, num_targets=4):
        """
        Инициализация генератора целей
        
        Args:
            num_targets: количество целей (по умолчанию 4)
        """
        self.num_targets = num_targets
        self.targets = []
    
    def generate_targets(self):
        """Генерация целей в случайных точках (1 цель на четверть круга)"""
        self.targets = []
        
        # Разделение на 4 четверти
        quarters = [
            (0, 90),      # Первая четверть (0-90°)
            (90, 180),    # Вторая четверть (90-180°)
            (180, 270),   # Третья четверть (180-270°)
            (270, 360)    # Четвёртая четверть (270-360°)
        ]
        
        # Генерация целей
        for i in range(min(self.num_targets, 4)):
            quarter = quarters[i % len(quarters)]
            min_azimuth, max_azimuth = quarter
            
            # Случайный азимут в пределах четверти
            azimuth = random.uniform(min_azimuth, max_azimuth)
            azimuth_rad = math.radians(azimuth)
            
            # Случайная дальность (от 50 до 300 км)
            range_km = random.uniform(50, 300)
            
            # Случайная высота (от 1 до 12 км)
            height_km = random.uniform(1, 12)
            
            # Случайная скорость (от 200 до 800 км/ч)
            speed_kmh = random.uniform(200, 800)
            
            # Преобразование в декартовы координаты для отображения на сетке
            # X координата (дальность в км, масштабированная)
            x_coord = range_km / 5  # Масштаб для сетки (0-60)
            
            # Y координата (высота в км, масштабированная)
            y_coord = height_km  # Масштаб для сетки (-5 до 15)
            
            target = {
                'id': i + 1,
                'azimuth': azimuth,
                'range': range_km,
                'height': height_km,
                'speed': speed_kmh,
                'x': x_coord,
                'y': y_coord,
                'angle': 0.0  # Угол места
            }
            
            self.targets.append(target)
        
        return self.targets
    
    def get_targets(self):
        """Получение списка целей"""
        return self.targets


