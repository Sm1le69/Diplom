from kivy.uix.floatlayout import FloatLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.core.window import Window
from kivy.app import App
import json
import os
from datetime import datetime


class ResultsWindow(FloatLayout):
    """Окно последних результатов"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        # Полупрозрачный фон
        from kivy.graphics import Color, Rectangle
        with self.canvas.before:
            Color(0, 0, 0, 0.8)
            self.bg_rect = Rectangle(size=Window.size, pos=self.pos)
        
        self.bind(size=self._update_bg, pos=self._update_bg)
        
        # Центральная панель
        panel_width = 1000
        panel_height = 700
        panel_x = Window.width // 2 - panel_width // 2
        panel_y = Window.height // 2 - panel_height // 2
        
        # Заголовок
        title = Label(
            text='Последние результаты',
            size_hint=(None, None),
            size=(panel_width, 50),
            pos=(panel_x, panel_y + panel_height - 50),
            font_size=32,
            color=(1, 1, 1, 1)
        )
        self.add_widget(title)
        
        # Кнопка закрытия (крестик)
        close_btn = Button(
            text='✕',
            size_hint=(None, None),
            size=(40, 40),
            pos=(panel_x + panel_width - 50, panel_y + panel_height - 50),
            font_size=24,
            background_color=(0.8, 0.2, 0.2, 1)
        )
        close_btn.bind(on_press=self.on_close)
        self.add_widget(close_btn)
        
        # Таблица результатов
        table_container = FloatLayout(
            size_hint=(None, None),
            size=(panel_width - 40, panel_height - 120),
            pos=(panel_x + 20, panel_y + 20)
        )
        
        # Заголовки таблицы
        headers = ['№', 'Группа', 'Фамилия', 'Время', 'Отметка']
        header_width = (panel_width - 40) // len(headers)
        
        for i, header in enumerate(headers):
            header_label = Label(
                text=header,
                size_hint=(None, None),
                size=(header_width, 40),
                pos=(panel_x + 20 + i * header_width, panel_y + panel_height - 100),
                font_size=18,
                color=(1, 1, 0, 1),
                bold=True
            )
            self.add_widget(header_label)
        
        # Область прокрутки для результатов
        scroll = ScrollView(
            size_hint=(None, None),
            size=(panel_width - 40, panel_height - 160),
            pos=(panel_x + 20, panel_y + 20)
        )
        
        self.results_layout = GridLayout(
            cols=len(headers),
            size_hint_y=None,
            spacing=[2, 2]
        )
        self.results_layout.bind(minimum_height=self.results_layout.setter('height'))
        
        scroll.add_widget(self.results_layout)
        self.add_widget(scroll)
        
        # Загрузка результатов
        self.load_results()
        
        Window.bind(on_resize=self.on_window_resize)
    
    def _update_bg(self, instance, value):
        """Обновление фона"""
        self.bg_rect.size = instance.size
        self.bg_rect.pos = instance.pos
    
    def on_window_resize(self, window, width, height):
        """Обновление позиций при изменении размера окна"""
        panel_width = 1000
        panel_height = 700
        panel_x = width // 2 - panel_width // 2
        panel_y = height // 2 - panel_height // 2
    
    def load_results(self):
        """Загрузка последних 10 результатов из файла"""
        results_file = 'results.json'
        
        if not os.path.exists(results_file):
            # Если файла нет, показываем пустую таблицу
            no_data_label = Label(
                text='Нет сохраненных результатов',
                size_hint=(None, None),
                size=(800, 40),
                pos=(Window.width // 2 - 400, Window.height // 2),
                font_size=20,
                color=(1, 1, 1, 1)
            )
            self.add_widget(no_data_label)
            return
        
        try:
            with open(results_file, 'r', encoding='utf-8') as f:
                results = json.load(f)
            
            # Берем последние 10 результатов
            recent_results = results[-10:] if len(results) > 10 else results
            
            # Очистка предыдущих результатов
            self.results_layout.clear_widgets()
            
            # Добавление результатов в таблицу
            for idx, result in enumerate(reversed(recent_results), 1):
                # Порядковый номер
                num_label = Label(
                    text=str(idx),
                    size_hint_y=None,
                    height=40,
                    font_size=16,
                    color=(1, 1, 1, 1)
                )
                self.results_layout.add_widget(num_label)
                
                # Группа
                group_label = Label(
                    text=str(result.get('group', '')),
                    size_hint_y=None,
                    height=40,
                    font_size=16,
                    color=(1, 1, 1, 1)
                )
                self.results_layout.add_widget(group_label)
                
                # Фамилия
                surname_label = Label(
                    text=result.get('surname', ''),
                    size_hint_y=None,
                    height=40,
                    font_size=16,
                    color=(1, 1, 1, 1)
                )
                self.results_layout.add_widget(surname_label)
                
                # Время
                time_label = Label(
                    text=result.get('time', ''),
                    size_hint_y=None,
                    height=40,
                    font_size=16,
                    color=(1, 1, 1, 1)
                )
                self.results_layout.add_widget(time_label)
                
                # Отметка
                grade_label = Label(
                    text=str(result.get('grade', '')),
                    size_hint_y=None,
                    height=40,
                    font_size=16,
                    color=(1, 1, 1, 1)
                )
                self.results_layout.add_widget(grade_label)
        
        except Exception as e:
            print(f"Ошибка загрузки результатов: {e}")
    
    def on_close(self, instance):
        """Обработка нажатия кнопки закрытия"""
        self.parent.remove_widget(self)

