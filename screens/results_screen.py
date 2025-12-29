from kivy.uix.floatlayout import FloatLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.core.window import Window
from kivy.app import App
from kivy.graphics import Color, Rectangle


class ResultsScreen(FloatLayout):
    """Экран результатов после завершения практики"""
    
    def __init__(self, practice_session, **kwargs):
        super().__init__(**kwargs)
        
        self.practice_session = practice_session
        results = practice_session.get_results()
        
        # Полупрозрачный фон
        with self.canvas.before:
            Color(0, 0, 0, 0.9)
            self.bg_rect = Rectangle(size=Window.size, pos=self.pos)
        
        self.bind(size=self._update_bg, pos=self._update_bg)
        
        # Центральная панель
        panel_width = 1400
        panel_height = 800
        panel_x = Window.width // 2 - panel_width // 2
        panel_y = Window.height // 2 - panel_height // 2
        
        # Заголовок
        title = Label(
            text='Результаты практики',
            size_hint=(None, None),
            size=(panel_width, 60),
            pos=(panel_x, panel_y + panel_height - 60),
            font_size=36,
            color=(1, 1, 1, 1)
        )
        self.add_widget(title)
        
        # Информация о студенте
        info_text = f"Группа: {results['group']} | Фамилия: {results['surname']} | Время: {results['time']} | Отметка: {results['grade']}"
        info_label = Label(
            text=info_text,
            size_hint=(None, None),
            size=(panel_width - 40, 40),
            pos=(panel_x + 20, panel_y + panel_height - 120),
            font_size=20,
            color=(1, 1, 1, 1)
        )
        self.add_widget(info_label)
        
        # Разделение на две части
        table_width = (panel_width - 60) // 2
        table_height = panel_height - 180
        
        # Левая таблица - реальные координаты
        real_title = Label(
            text='Реальные координаты целей',
            size_hint=(None, None),
            size=(table_width, 40),
            pos=(panel_x + 20, panel_y + panel_height - 160),
            font_size=22,
            color=(0, 1, 0, 1),
            bold=True
        )
        self.add_widget(real_title)
        
        real_table = self.create_table(
            panel_x + 20,
            panel_y + 20,
            table_width,
            table_height,
            results['targets'],
            is_real=True
        )
        self.add_widget(real_table)
        
        # Правая таблица - введённые координаты
        user_title = Label(
            text='Введённые координаты',
            size_hint=(None, None),
            size=(table_width, 40),
            pos=(panel_x + 40 + table_width, panel_y + panel_height - 160),
            font_size=22,
            color=(1, 1, 0, 1),
            bold=True
        )
        self.add_widget(user_title)
        
        user_table = self.create_table(
            panel_x + 40 + table_width,
            panel_y + 20,
            table_width,
            table_height,
            results['measurements'],
            is_real=False
        )
        self.add_widget(user_table)
        
        # Кнопка "В главное меню"
        back_btn = Button(
            text='В главное меню',
            size_hint=(None, None),
            size=(200, 50),
            pos=(Window.width // 2 - 100, panel_y + 20),
            font_size=20,
            background_color=(0.2, 0.6, 0.8, 1)
        )
        back_btn.bind(on_press=self.on_back)
        self.add_widget(back_btn)
        
        Window.bind(on_resize=self.on_window_resize)
    
    def _update_bg(self, instance, value):
        """Обновление фона"""
        self.bg_rect.size = instance.size
        self.bg_rect.pos = instance.pos
    
    def on_window_resize(self, window, width, height):
        """Обновление позиций при изменении размера окна"""
        pass
    
    def create_table(self, x, y, width, height, data, is_real=True):
        """Создание таблицы с данными"""
        container = FloatLayout(
            size_hint=(None, None),
            size=(width, height),
            pos=(x, y)
        )
        
        # Заголовки
        if is_real:
            headers = ['ID', 'X', 'Y', 'Азимут', 'Дальность', 'Высота']
        else:
            headers = ['ID', 'X', 'Y', 'Азимут', 'Дальность', 'Высота', 'Оценка']
        
        header_height = 35
        col_width = width / len(headers)
        
        for i, header in enumerate(headers):
            header_label = Label(
                text=header,
                size_hint=(None, None),
                size=(col_width, header_height),
                pos=(x + i * col_width, y + height - header_height),
                font_size=14,
                color=(1, 1, 1, 1),
                bold=True
            )
            header_label.bind(texture_size=header_label.setter('size'))
            self.add_widget(header_label)
        
        # Область прокрутки
        scroll = ScrollView(
            size_hint=(None, None),
            size=(width, height - header_height),
            pos=(x, y)
        )
        
        table_layout = GridLayout(
            cols=len(headers),
            size_hint_y=None,
            spacing=[1, 1]
        )
        table_layout.bind(minimum_height=table_layout.setter('height'))
        
        # Данные
        for item in data:
            # ID
            id_label = Label(
                text=str(item.get('id', '')),
                size_hint_y=None,
                height=30,
                font_size=12,
                color=(1, 1, 1, 1)
            )
            table_layout.add_widget(id_label)
            
            # X
            x_label = Label(
                text=f"{item.get('x', 0):.2f}",
                size_hint_y=None,
                height=30,
                font_size=12,
                color=(1, 1, 1, 1)
            )
            table_layout.add_widget(x_label)
            
            # Y
            y_label = Label(
                text=f"{item.get('y', 0):.2f}",
                size_hint_y=None,
                height=30,
                font_size=12,
                color=(1, 1, 1, 1)
            )
            table_layout.add_widget(y_label)
            
            # Азимут
            az_label = Label(
                text=f"{item.get('azimuth', 0):.1f}°",
                size_hint_y=None,
                height=30,
                font_size=12,
                color=(1, 1, 1, 1)
            )
            table_layout.add_widget(az_label)
            
            # Дальность
            range_label = Label(
                text=f"{item.get('range', 0):.2f}",
                size_hint_y=None,
                height=30,
                font_size=12,
                color=(1, 1, 1, 1)
            )
            table_layout.add_widget(range_label)
            
            # Высота
            height_label = Label(
                text=f"{item.get('height', 0):.2f}",
                size_hint_y=None,
                height=30,
                font_size=12,
                color=(1, 1, 1, 1)
            )
            table_layout.add_widget(height_label)
            
            # Оценка (только для пользовательских данных)
            if not is_real:
                # Вычисление оценки для этого измерения
                score = self.calculate_item_score(item)
                score_label = Label(
                    text=f"{score:.1f}",
                    size_hint_y=None,
                    height=30,
                    font_size=12,
                    color=(0, 1, 0, 1) if score >= 8 else (1, 1, 0, 1) if score >= 5 else (1, 0, 0, 1)
                )
                table_layout.add_widget(score_label)
        
        scroll.add_widget(table_layout)
        container.add_widget(scroll)
        
        return container
    
    def calculate_item_score(self, measurement):
        """Расчёт оценки для одного измерения"""
        # Упрощённый расчёт (можно улучшить)
        targets = self.practice_session.targets
        target_id = measurement.get('target_id')
        
        for target in targets:
            if target['id'] == target_id:
                x_error = abs(measurement['x'] - target['x'])
                y_error = abs(measurement['y'] - target['y'])
                error = (x_error**2 + y_error**2)**0.5
                
                if error <= 1.0:
                    return 10.0
                else:
                    return max(0, 10 * (1 - error / 3))
        
        return 0.0
    
    def on_back(self, instance):
        """Возврат в главное меню"""
        # Сохранение результатов
        self.save_results()
        
        app = App.get_running_app()
        if hasattr(app, 'show_main_menu'):
            app.show_main_menu()
    
    def save_results(self):
        """Сохранение результатов в файл"""
        import json
        import os
        
        results = self.practice_session.get_results()
        results_file = 'results.json'
        
        # Загрузка существующих результатов
        if os.path.exists(results_file):
            with open(results_file, 'r', encoding='utf-8') as f:
                all_results = json.load(f)
        else:
            all_results = []
        
        # Добавление нового результата
        result_entry = {
            'group': results['group'],
            'surname': results['surname'],
            'time': results['time'],
            'grade': results['grade'],
            'date': results['date']
        }
        
        all_results.append(result_entry)
        
        # Сохранение (оставляем только последние 100 записей)
        all_results = all_results[-100:]
        
        with open(results_file, 'w', encoding='utf-8') as f:
            json.dump(all_results, f, ensure_ascii=False, indent=2)


