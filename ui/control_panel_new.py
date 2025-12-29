from kivy.uix.floatlayout import FloatLayout
from kivy.uix.widget import Widget
from kivy.uix.button import Button
from kivy.uix.checkbox import CheckBox
from kivy.uix.label import Label
from kivy.graphics import Color, Rectangle, Ellipse, Line
from kivy.core.window import Window
import math


class ControlPanelNew(FloatLayout):
    """Правая вертикальная панель управления"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        # Цвета (приближены к реальному интерфейсу)
        self.panel_color = (0.35, 0.35, 0.35, 1)  # Более тёмный серый фон панели
        self.active_color = (0, 1, 0, 1)  # Зелёный для активных элементов
        self.inactive_color = (0.2, 0.2, 0.2, 1)  # Тёмно-серый для неактивных кнопок
        self.text_color = (1, 1, 1, 1)  # Белый текст
        
        # Состояния элементов
        self.checkboxes_state = {
            'VIDEO': False,
            'GRID': True,
            'MARKS': True,
            'ADS-B': False
        }
        
        self.mode_buttons_state = {
            'PAP': False,
            'ARU': False,
            'SHARU': False,
            'SDC': False,
            'PROT': False,
            'PARAM': False
        }
        
        # Индикаторы
        self.azimuth_value = 0.0
        self.elevation_value = 0.0
        self.kv_value = 0.0
        
        # Привязываем перерисовку к изменению размера и позиции
        self.bind(size=self._on_size, pos=self._on_pos)
        
        # Вызываем redraw после установки размеров (если они уже установлены)
        # Это нужно для случая, когда панель создается с уже заданными размерами
        from kivy.clock import Clock
        Clock.schedule_once(lambda dt: self._check_and_redraw(), 0)
    
    def _check_and_redraw(self):
        """Проверка и перерисовка, если размеры установлены"""
        if self.width > 0 and self.height > 0:
            self.redraw()
    
    def _on_size(self, instance, value):
        """Обработка изменения размера"""
        if self.width > 0 and self.height > 0:
            self.redraw()
    
    def _on_pos(self, instance, value):
        """Обработка изменения позиции"""
        if self.width > 0 and self.height > 0:
            self.redraw()
    
    def redraw(self, *args):
        """Перерисовка панели"""
        # Не перерисовываем, если размеры не установлены
        if self.width <= 0 or self.height <= 0:
            return
        
        self.canvas.before.clear()
        
        with self.canvas.before:
            # Фон панели
            Color(*self.panel_color)
            Rectangle(pos=self.pos, size=self.size)
        
        # Очистка виджетов
        self.clear_widgets()
        
        # Параметры - используем фактические размеры
        panel_width = self.width
        panel_height = self.height
        margin = 10
        item_height = 40
        spacing = 10
        y_pos = panel_height - margin
        
        # Чекбоксы
        checkbox_labels = ['ВИДЕО', 'СЕТКА', 'ОТМЕТКИ', 'ADS-B']
        for i, label_text in enumerate(checkbox_labels):
            key = label_text.replace('СЕТКА', 'GRID').replace('ОТМЕТКИ', 'MARKS')
            
            # Чекбокс
            checkbox = CheckBox(
                active=self.checkboxes_state.get(key, False),
                size_hint=(None, None),
                size=(30, 30),
                pos=(margin, y_pos - i * (item_height + spacing) - 5)
            )
            checkbox.bind(active=lambda instance, value, k=key: self.on_checkbox_change(k, value))
            self.add_widget(checkbox)
            
            # Метка
            label = Label(
                text=label_text,
                size_hint=(None, None),
                size=(panel_width - 50, 30),
                pos=(margin + 35, y_pos - i * (item_height + spacing)),
                font_size=16,
                color=self.text_color,
                halign='left'
            )
            label.bind(texture_size=label.setter('size'))
            self.add_widget(label)
        
        y_pos -= len(checkbox_labels) * (item_height + spacing) + 20
        
        # Кнопки режимов
        mode_buttons = ['ПАП', 'АРУ', 'ШАРУ', 'СДЦ', 'ПРОТ', 'ПАРАМ']
        button_width = panel_width - 2 * margin
        button_height = 35
        
        for i, button_text in enumerate(mode_buttons):
            key = button_text.replace('ПАП', 'PAP').replace('АРУ', 'ARU').replace('ШАРУ', 'SHARU').replace('СДЦ', 'SDC').replace('ПРОТ', 'PROT').replace('ПАРАМ', 'PARAM')
            
            is_active = self.mode_buttons_state.get(key, False)
            btn_color = self.active_color if is_active else self.inactive_color
            
            button = Button(
                text=button_text,
                size_hint=(None, None),
                size=(button_width, button_height),
                pos=(margin, y_pos - i * (button_height + spacing)),
                font_size=14,
                background_color=btn_color
            )
            button.bind(on_press=lambda instance, k=key: self.on_mode_button_press(k))
            self.add_widget(button)
        
        y_pos -= len(mode_buttons) * (button_height + spacing) + 20
        
        # Числовые индикаторы
        indicators = [
            ('AZ', self.azimuth_value, '°'),
            ('YM', self.elevation_value, '°'),
            ('KV', self.kv_value, '')
        ]
        
        for i, (name, value, unit) in enumerate(indicators):
            # Метка
            label = Label(
                text=f"{name}:",
                size_hint=(None, None),
                size=(60, 25),
                pos=(margin, y_pos - i * 30),
                font_size=14,
                color=self.text_color,
                halign='left'
            )
            label.bind(texture_size=label.setter('size'))
            self.add_widget(label)
            
            # Значение
            value_label = Label(
                text=f"{value:.1f}{unit}",
                size_hint=(None, None),
                size=(panel_width - margin - 70, 25),
                pos=(margin + 65, y_pos - i * 30),
                font_size=14,
                color=self.active_color,
                halign='left'
            )
            value_label.bind(texture_size=value_label.setter('size'))
            self.add_widget(value_label)
        
        y_pos -= len(indicators) * 30 + 20
        
        # Мини-радар (круговой индикатор направления)
        radar_size = min(panel_width - 2 * margin, 100)
        radar_x = margin + (panel_width - 2 * margin - radar_size) / 2
        radar_y = y_pos - radar_size
        
        mini_radar = MiniRadarIndicator(
            size_hint=(None, None),
            size=(radar_size, radar_size),
            pos=(radar_x, radar_y)
        )
        self.add_widget(mini_radar)
        self.mini_radar = mini_radar
    
    def on_checkbox_change(self, key, value):
        """Обработка изменения чекбокса"""
        self.checkboxes_state[key] = value
        # Можно добавить логику обработки
    
    def on_mode_button_press(self, key):
        """Обработка нажатия кнопки режима"""
        # Переключение состояния
        self.mode_buttons_state[key] = not self.mode_buttons_state.get(key, False)
        self.redraw()
    
    def update_indicators(self, azimuth, elevation, kv):
        """Обновление индикаторов"""
        self.azimuth_value = azimuth
        self.elevation_value = elevation
        self.kv_value = kv
        self.redraw()
    
    def update_angles(self, azimuth, elevation):
        """Обновление углов для отображения"""
        self.azimuth_value = azimuth
        self.elevation_value = elevation
        if hasattr(self, 'mini_radar'):
            self.mini_radar.set_azimuth(azimuth)
        self.redraw()


class MiniRadarIndicator(Widget):
    """Мини-радар для отображения направления"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.azimuth = 0.0
        self.bind(size=self.redraw, pos=self.redraw)
        self.redraw()
    
    def redraw(self, *args):
        """Перерисовка мини-радара"""
        self.canvas.clear()
        
        with self.canvas:
            # Фон
            Color(0, 0, 0, 1)
            from kivy.graphics import Rectangle
            Rectangle(pos=self.pos, size=self.size)
            
            # Круг
            center_x = self.x + self.width / 2
            center_y = self.y + self.height / 2
            radius = min(self.width, self.height) / 2 - 5
            
            Color(0, 1, 0.4, 1)
            from kivy.graphics import Ellipse
            Ellipse(
                pos=(center_x - radius, center_y - radius),
                size=(radius * 2, radius * 2)
            )
            
            # Линия направления
            import math
            az_rad = math.radians(self.azimuth)
            line_x = center_x + radius * math.cos(az_rad)
            line_y = center_y + radius * math.sin(az_rad)
            
            Color(1, 1, 0, 1)
            Line(points=[center_x, center_y, line_x, line_y], width=2)
            
            # Центр
            Color(0, 1, 0.4, 1)
            Ellipse(
                pos=(center_x - 3, center_y - 3),
                size=(6, 6)
            )
    
    def set_azimuth(self, azimuth):
        """Установка азимута"""
        self.azimuth = azimuth % 360
        self.redraw()

