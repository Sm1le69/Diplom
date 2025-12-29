from kivy.uix.floatlayout import FloatLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from kivy.uix.checkbox import CheckBox
from kivy.core.window import Window
from kivy.app import App


class PracticeMenu(FloatLayout):
    """Меню настройки практики"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        # Фон
        from kivy.uix.image import Image
        self.background = Image(
            source='resources/background.jpg',
            allow_stretch=True,
            keep_ratio=False
        )
        self.add_widget(self.background)
        
        # Затемнение фона (поверх фона, но под остальными элементами)
        from kivy.uix.widget import Widget
        from kivy.graphics import Color, Rectangle
        
        class DarkOverlay(Widget):
            def __init__(self, **kwargs):
                super().__init__(**kwargs)
                self.size_hint = (1, 1)
                with self.canvas:
                    Color(0, 0, 0, 0.6)  # Полупрозрачный чёрный (60% непрозрачности)
                    self.rect = Rectangle(size=Window.size, pos=(0, 0))
                self.bind(size=self._update_rect, pos=self._update_rect)
            
            def _update_rect(self, instance, value):
                if hasattr(self, 'rect'):
                    self.rect.size = Window.size
                    self.rect.pos = (0, 0)
        
        self.dark_overlay = DarkOverlay()
        self.add_widget(self.dark_overlay)
        
        # Логотип
        self.logo = Image(
            source='resources/logo.png',
            size_hint=(None, None),
            size=(200, 200),
            pos=(Window.width - 220, 20)
        )
        self.add_widget(self.logo)
        
        # Центральная панель
        panel_width = 500
        panel_height = 600
        panel_x = Window.width // 2 - panel_width // 2
        panel_y = Window.height // 2 - panel_height // 2
        
        # Заголовок
        title = Label(
            text='Настройка практики',
            size_hint=(None, None),
            size=(panel_width, 50),
            pos=(panel_x, panel_y + panel_height - 50),
            font_size=32,
            color=(1, 1, 1, 1)
        )
        self.add_widget(title)
        
        # Поле ввода группы
        group_label = Label(
            text='Номер учебной группы (6 цифр):',
            size_hint=(None, None),
            size=(panel_width - 40, 30),
            pos=(panel_x + 20, panel_y + panel_height - 120),
            font_size=18,
            color=(1, 1, 1, 1),
            halign='left'
        )
        group_label.bind(texture_size=group_label.setter('size'))
        self.add_widget(group_label)
        
        self.group_input = TextInput(
            multiline=False,
            size_hint=(None, None),
            size=(panel_width - 40, 40),
            pos=(panel_x + 20, panel_y + panel_height - 160),
            font_size=20,
            input_filter='int',
            foreground_color=(0, 0, 0, 1)
        )
        # Ограничиваем длину до 6 символов через обработчик текста
        self.group_input.bind(text=self._limit_group_length)
        self.add_widget(self.group_input)
        
        # Поле ввода фамилии
        surname_label = Label(
            text='Фамилия:',
            size_hint=(None, None),
            size=(panel_width - 40, 30),
            pos=(panel_x + 20, panel_y + panel_height - 220),
            font_size=18,
            color=(1, 1, 1, 1),
            halign='left'
        )
        surname_label.bind(texture_size=surname_label.setter('size'))
        self.add_widget(surname_label)
        
        self.surname_input = TextInput(
            multiline=False,
            size_hint=(None, None),
            size=(panel_width - 40, 40),
            pos=(panel_x + 20, panel_y + panel_height - 260),
            font_size=20,
            foreground_color=(0, 0, 0, 1)
        )
        self.add_widget(self.surname_input)
        
        # Выбор помех
        noise_label = Label(
            text='Выбор помех:',
            size_hint=(None, None),
            size=(panel_width - 40, 30),
            pos=(panel_x + 20, panel_y + panel_height - 320),
            font_size=18,
            color=(1, 1, 1, 1),
            halign='left'
        )
        noise_label.bind(texture_size=noise_label.setter('size'))
        self.add_widget(noise_label)
        
        # Чекбоксы помех (пока заглушки, названия будут реализованы позже)
        self.noise_checkboxes = {}
        noise_y = panel_y + panel_height - 360
        
        # Пример чекбоксов (можно будет расширить)
        noise_types = ['Помеха 1', 'Помеха 2', 'Помеха 3']
        for i, noise_type in enumerate(noise_types):
            checkbox = CheckBox(
                size_hint=(None, None),
                size=(30, 30),
                pos=(panel_x + 20, noise_y - i * 40)
            )
            self.noise_checkboxes[noise_type] = checkbox
            self.add_widget(checkbox)
            
            noise_type_label = Label(
                text=noise_type,
                size_hint=(None, None),
                size=(200, 30),
                pos=(panel_x + 60, noise_y - i * 40),
                font_size=16,
                color=(1, 1, 1, 1),
                halign='left'
            )
            noise_type_label.bind(texture_size=noise_type_label.setter('size'))
            self.add_widget(noise_type_label)
        
        # Кнопки
        button_width = 150
        button_height = 50
        button_y = panel_y + 50
        
        # Кнопка "Отмена"
        self.cancel_btn = Button(
            text='Отмена',
            size_hint=(None, None),
            size=(button_width, button_height),
            pos=(panel_x + 50, button_y),
            font_size=20,
            background_color=(0.6, 0.6, 0.6, 1)
        )
        self.cancel_btn.bind(on_press=self.on_cancel)
        self.add_widget(self.cancel_btn)
        
        # Кнопка "Начать"
        self.start_btn = Button(
            text='Начать',
            size_hint=(None, None),
            size=(button_width, button_height),
            pos=(panel_x + panel_width - button_width - 50, button_y),
            font_size=20,
            background_color=(0.2, 0.8, 0.2, 1)
        )
        self.start_btn.bind(on_press=self.on_start)
        self.add_widget(self.start_btn)
        
        Window.bind(on_resize=self.on_window_resize)
    
    
    def _limit_group_length(self, instance, value):
        """Обрезаем номер группы до 6 цифр."""
        if len(value) > 6:
            instance.text = value[:6]
    
    def on_window_resize(self, window, width, height):
        """Обновление позиций при изменении размера окна"""
        self.logo.pos = (width - 220, 20)
    
    def on_cancel(self, instance):
        """Обработка нажатия кнопки Отмена"""
        app = App.get_running_app()
        if hasattr(app, 'show_main_menu'):
            app.show_main_menu()
    
    def on_start(self, instance):
        """Обработка нажатия кнопки Начать"""
        # Валидация данных
        group = self.group_input.text.strip()
        surname = self.surname_input.text.strip()
        
        if len(group) != 6 or not group.isdigit():
            # Можно добавить сообщение об ошибке
            print("Ошибка: номер группы должен состоять из 6 цифр")
            return
        
        if not surname:
            print("Ошибка: введите фамилию")
            return
        
        # Получение выбранных помех
        selected_noises = [noise for noise, checkbox in self.noise_checkboxes.items() if checkbox.active]
        
        # Передача данных в приложение и переход к экрану радара
        app = App.get_running_app()
        if hasattr(app, 'start_practice'):
            app.start_practice(group, surname, selected_noises)

