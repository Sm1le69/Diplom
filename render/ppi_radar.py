from kivy.uix.widget import Widget
from kivy.graphics import Color, Line, Ellipse
from kivy.clock import Clock
import math


class PPIRadar(Widget):
    """Радиолокационный индикатор PPI (Plan Position Indicator)"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        # Цвета (максимально близко к реальному индикатору)
        # Фон остаётся чёрным, окружности и луч - тонкие зелёные линии без заливки
        self.bg_color = (0, 0, 0, 1)  # Чёрный фон
        self.circle_color = (0, 1, 0.4, 1)  # Зелёный #00FF66
        self.beam_color = (0, 1, 0.4, 1)  # Ярко-зелёный луч
        self.text_color = (1, 1, 1, 1)  # Белый текст
        
        # Параметры радара
        self.max_range = 320  # Максимальная дальность
        self.current_azimuth = 0.0  # Текущий азимут луча (градусы)
        self.rotation_speed = 0.0  # Скорость вращения (градусы/сек)
        self.beam_width = 5.0  # Ширина луча в градусах (±2.5°)
        
        # Дальности для подписей
        self.range_labels = [40, 80, 120, 200, 280, 320]
        
        # Цели для отображения
        self.targets = []
        
        self.bind(size=self.redraw, pos=self.redraw)
        
        # Запуск анимации
        Clock.schedule_interval(self.update, 1/60)
    
    def update(self, dt):
        """Обновление анимации"""
        # Обновление азимута
        self.current_azimuth += self.rotation_speed * dt
        
        # Нормализация угла
        if self.current_azimuth >= 360:
            self.current_azimuth -= 360
        if self.current_azimuth < 0:
            self.current_azimuth += 360
        
        self.redraw()
    
    def redraw(self, *args):
        """Перерисовка радара"""
        self.canvas.clear()
        
        with self.canvas:
            # Фон
            Color(*self.bg_color)
            from kivy.graphics import Rectangle
            Rectangle(pos=self.pos, size=self.size)
            
            # Центр и радиус
            center_x = self.x + self.width / 2
            center_y = self.y + self.height / 2
            radius = min(self.width, self.height) / 2 - 20
            
            # Концентрические окружности (только контур, без заливки)
            Color(*self.circle_color)
            for range_val in self.range_labels:
                circle_radius = (range_val / self.max_range) * radius
                Line(circle=(center_x, center_y, circle_radius), width=1)
            
            # Радиальные линии (азимуты)
            num_radials = 8  # 8 линий через 45 градусов
            for i in range(num_radials):
                angle = i * 360 / num_radials
                angle_rad = math.radians(angle)
                x_end = center_x + radius * math.cos(angle_rad)
                y_end = center_y + radius * math.sin(angle_rad)
                Line(points=[center_x, center_y, x_end, y_end], width=1)
            
            # Подписи азимутов
            from kivy.core.text import Label as CoreLabel
            azimuth_labels = [0, 90, 180, 270]
            for az in azimuth_labels:
                az_rad = math.radians(az)
                label_x = center_x + (radius + 15) * math.cos(az_rad)
                label_y = center_y + (radius + 15) * math.sin(az_rad)
                
                label = CoreLabel(text=f"{az}°", font_size=12, color=self.text_color)
                label.refresh()
                texture = label.texture
                Color(*self.text_color)
                Rectangle(
                    texture=texture,
                    pos=(label_x - texture.width / 2, label_y - texture.height / 2),
                    size=texture.size
                )
            
            # Подписи дальностей
            for range_val in self.range_labels:
                label = CoreLabel(text=str(range_val), font_size=10, color=self.text_color)
                label.refresh()
                texture = label.texture
                Color(*self.text_color)
                Rectangle(
                    texture=texture,
                    pos=(center_x + (range_val / self.max_range) * radius - texture.width / 2, center_y - 20),
                    size=texture.size
                )
            
            # Луч сканирования
            Color(*self.beam_color)
            beam_angle_rad = math.radians(self.current_azimuth)
            beam_x = center_x + radius * math.cos(beam_angle_rad)
            beam_y = center_y + radius * math.sin(beam_angle_rad)
            Line(points=[center_x, center_y, beam_x, beam_y], width=2)
            
            # Центр (точка станции)
            Color(*self.circle_color)
            Ellipse(
                pos=(center_x - 5, center_y - 5),
                size=(10, 10)
            )
            
            # Отображение целей (только если луч радара на них наведён)
            Color(1, 1, 0, 1)  # Жёлтый для целей
            for target in self.targets:
                if 'azimuth' in target and 'range' in target:
                    target_azimuth = target['azimuth']
                    # Проверка, находится ли цель в зоне действия луча радара
                    # Нормализация углов для сравнения
                    angle_diff = abs((target_azimuth - self.current_azimuth + 180) % 360 - 180)
                    
                    # Показываем цель только если она в пределах луча
                    if angle_diff > self.beam_width / 2:
                        continue
                    
                    az_rad = math.radians(target['azimuth'])
                    range_ratio = target['range'] / self.max_range
                    target_x = center_x + radius * range_ratio * math.cos(az_rad)
                    target_y = center_y + radius * range_ratio * math.sin(az_rad)
                    
                    # Точка цели
                    Ellipse(
                        pos=(target_x - 3, target_y - 3),
                        size=(6, 6)
                    )
    
    def set_targets(self, targets):
        """Установка целей для отображения"""
        self.targets = targets
        self.redraw()
    
    def rotate_left(self):
        """Вращение против часовой стрелки"""
        self.rotation_speed = -30  # градусов в секунду
    
    def rotate_right(self):
        """Вращение по часовой стрелке"""
        self.rotation_speed = 30  # градусов в секунду
    
    def stop_rotation(self):
        """Остановка вращения"""
        self.rotation_speed = 0
    
    def set_azimuth(self, azimuth):
        """Установка азимута"""
        self.current_azimuth = azimuth % 360
        self.redraw()

