from kivy.uix.widget import Widget
from kivy.graphics import Color, Line, Rectangle
from kivy.core.window import Window
import math


class CartesianGrid(Widget):
    """Декартова координатная сетка для отображения целей"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        # Цвета согласно требованиям
        self.bg_color = (0, 0, 0, 1)  # Чёрный фон
        self.grid_color = (0.12, 0.31, 1.0, 1)  # Синий #1E4FFF
        self.text_color = (1, 1, 1, 1)  # Белый текст
        self.reference_line_color = (1, 0, 0, 1)  # Красная опорная линия
        self.target_color = (1, 1, 0, 1)  # Жёлтый маркер цели
        
        # Параметры сетки
        self.x_min = 0
        self.x_max = 60
        self.y_min = -5
        self.y_max = 15
        
        # Опорный уровень (красная горизонтальная линия)
        self.reference_y = 5
        
        # Текущие углы (обновляются при движении мыши)
        self.current_azimuth = 0.0
        self.current_elevation = 0.0
        
        # Азимут радара (для определения видимости целей)
        self.radar_azimuth = 0.0
        self.radar_beam_width = 5.0  # Ширина луча в градусах (±2.5°)
        
        # Цели для отображения
        self.targets = []
        
        # Измерения пользователя
        self.user_measurements = []
        
        self.bind(size=self.redraw, pos=self.redraw)
        self.redraw()
    
    def redraw(self, *args):
        """Перерисовка сетки"""
        self.canvas.clear()
        
        with self.canvas:
            # Фон
            Color(*self.bg_color)
            Rectangle(pos=self.pos, size=self.size)
            
            # Вычисление масштаба
            width = self.width
            height = self.height
            
            x_range = self.x_max - self.x_min
            y_range = self.y_max - self.y_min
            
            x_scale = width / x_range
            y_scale = height / y_range
            
            # Сетка
            Color(*self.grid_color)
            
            # Вертикальные линии
            step_x = 10
            for x in range(int(self.x_min), int(self.x_max) + 1, step_x):
                if x == 0:
                    continue
                x_pixel = (x - self.x_min) * x_scale
                Line(points=[self.x + x_pixel, self.y, self.x + x_pixel, self.y + height], width=1)
            
            # Горизонтальные линии
            step_y = 5
            for y in range(int(self.y_min), int(self.y_max) + 1, step_y):
                if y == 0:
                    continue
                y_pixel = (y - self.y_min) * y_scale
                Line(points=[self.x, self.y + y_pixel, self.x + width, self.y + y_pixel], width=1)
            
            # Опорная линия (красная)
            Color(*self.reference_line_color)
            ref_y_pixel = (self.reference_y - self.y_min) * y_scale
            Line(points=[self.x, self.y + ref_y_pixel, self.x + width, self.y + ref_y_pixel], width=2)
            
            # Подписи осей
            Color(*self.text_color)
            from kivy.graphics import InstructionGroup
            from kivy.core.text import Label as CoreLabel
            
            # Подписи оси Y
            y_labels = [-5, 0, 5, 10, 15]
            for y_val in y_labels:
                y_pixel = (y_val - self.y_min) * y_scale
                label = CoreLabel(text=str(y_val), font_size=14, color=self.text_color)
                label.refresh()
                texture = label.texture
                self.canvas.add(Color(*self.text_color))
                self.canvas.add(Rectangle(
                    texture=texture,
                    pos=(self.x + 5, self.y + y_pixel - texture.height // 2),
                    size=texture.size
                ))
            
            # Подписи оси X
            x_labels = [20, 40, 60]
            for x_val in x_labels:
                x_pixel = (x_val - self.x_min) * x_scale
                label = CoreLabel(text=str(x_val), font_size=14, color=self.text_color)
                label.refresh()
                texture = label.texture
                self.canvas.add(Color(*self.text_color))
                self.canvas.add(Rectangle(
                    texture=texture,
                    pos=(self.x + x_pixel - texture.width // 2, self.y + 5),
                    size=texture.size
                ))
            
            # Отображение целей (только если луч радара на них наведён)
            Color(*self.target_color)
            for target in self.targets:
                if 'x' in target and 'y' in target and 'azimuth' in target:
                    # Проверка, находится ли цель в зоне действия луча радара
                    target_azimuth = target['azimuth']
                    # Нормализация углов для сравнения
                    angle_diff = abs((target_azimuth - self.radar_azimuth + 180) % 360 - 180)
                    
                    # Показываем цель только если она в пределах луча
                    if angle_diff > self.radar_beam_width / 2:
                        continue
                    x_pixel = (target['x'] - self.x_min) * x_scale
                    y_pixel = (target['y'] - self.y_min) * y_scale
                    
                    # Крестик цели
                    cross_size = 8
                    Line(points=[
                        self.x + x_pixel - cross_size, self.y + y_pixel,
                        self.x + x_pixel + cross_size, self.y + y_pixel
                    ], width=2)
                    Line(points=[
                        self.x + x_pixel, self.y + y_pixel - cross_size,
                        self.x + x_pixel, self.y + y_pixel + cross_size
                    ], width=2)
                    
                    # Подписи цели
                    if 'speed' in target and 'height' in target:
                        info_text = f"X:{target['x']:.1f} Y:{target['y']:.1f}\nV:{target.get('speed', 0):.1f} H:{target.get('height', 0):.1f}"
                        label = CoreLabel(text=info_text, font_size=10, color=self.text_color)
                        label.refresh()
                        texture = label.texture
                        self.canvas.add(Color(*self.text_color))
                        self.canvas.add(Rectangle(
                            texture=texture,
                            pos=(self.x + x_pixel + 10, self.y + y_pixel + 10),
                            size=texture.size
                        ))
            
            # Отображение измерений пользователя
            Color(0, 1, 0, 1)  # Зелёный для пользовательских измерений
            for measurement in self.user_measurements:
                if 'x' in measurement and 'y' in measurement:
                    x_pixel = (measurement['x'] - self.x_min) * x_scale
                    y_pixel = (measurement['y'] - self.y_min) * y_scale
                    
                    # Круг для пользовательского измерения
                    from kivy.graphics import Ellipse
                    self.canvas.add(Ellipse(
                        pos=(self.x + x_pixel - 5, self.y + y_pixel - 5),
                        size=(10, 10)
                    ))
        
        # Обновление показателей углов в левом верхнем углу
        self.update_angle_display()
    
    def update_angle_display(self):
        """Обновление показателей углов в левом верхнем углу"""
        # Углы обновляются через update_angles_from_mouse
        pass
    
    def set_targets(self, targets):
        """Установка целей для отображения"""
        self.targets = targets
        self.redraw()
    
    def set_radar_azimuth(self, azimuth):
        """Установка текущего азимута радара"""
        self.radar_azimuth = azimuth % 360
        self.redraw()
    
    def add_user_measurement(self, x, y):
        """Добавление измерения пользователя"""
        self.user_measurements.append({'x': x, 'y': y})
        self.redraw()
    
    def clear_user_measurements(self):
        """Очистка измерений пользователя"""
        self.user_measurements = []
        self.redraw()
    
    def pixel_to_coords(self, x_pixel, y_pixel):
        """Преобразование координат пикселя в координаты сетки"""
        width = self.width
        height = self.height
        
        x_range = self.x_max - self.x_min
        y_range = self.y_max - self.y_min
        
        x_scale = width / x_range
        y_scale = height / y_range
        
        # Относительные координаты от начала виджета
        rel_x = x_pixel - self.x
        rel_y = y_pixel - self.y
        
        # Координаты в системе сетки
        x_coord = self.x_min + rel_x / x_scale
        y_coord = self.y_min + (height - rel_y) / y_scale
        
        return x_coord, y_coord
    
    def update_angles_from_mouse(self, x_pixel, y_pixel):
        """Обновление углов на основе позиции мыши"""
        x_coord, y_coord = self.pixel_to_coords(x_pixel, y_pixel)
        
        # Вычисление углов (упрощённая модель)
        # Азимут зависит от X координаты
        self.current_azimuth = (x_coord / self.x_max) * 360
        
        # Угол места зависит от Y координаты
        self.current_elevation = ((y_coord - self.y_min) / (self.y_max - self.y_min)) * 60 - 30
        
        self.update_angle_display()
        self.redraw()

