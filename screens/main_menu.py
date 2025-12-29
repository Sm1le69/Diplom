from kivy.uix.floatlayout import FloatLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.core.window import Window
from kivy.app import App


class MainMenu(FloatLayout):
    """Главное меню приложения"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        # Фоновое изображение
        self.background = Image(
            source='resources/background.jpg',
            allow_stretch=True,
            keep_ratio=False
        )
        self.add_widget(self.background)
        
        # Логотип в правом нижнем углу
        self.logo = Image(
            source='resources/logo.png',
            size_hint=(None, None),
            size=(200, 200),
            pos=(Window.width - 220, 20)
        )
        self.add_widget(self.logo)
        
        # Кнопки меню
        button_width = 300
        button_height = 60
        button_spacing = 20
        start_y = Window.height // 2 + 100
        
        # Кнопка "Обучение"
        self.training_btn = Button(
            text='Обучение',
            size_hint=(None, None),
            size=(button_width, button_height),
            pos=(Window.width // 2 - button_width // 2, start_y),
            font_size=24,
            background_color=(0.2, 0.6, 0.8, 1)
        )
        self.training_btn.bind(on_press=self.on_training)
        self.add_widget(self.training_btn)
        
        # Кнопка "Практика"
        self.practice_btn = Button(
            text='Практика',
            size_hint=(None, None),
            size=(button_width, button_height),
            pos=(Window.width // 2 - button_width // 2, start_y - (button_height + button_spacing)),
            font_size=24,
            background_color=(0.2, 0.6, 0.8, 1)
        )
        self.practice_btn.bind(on_press=self.on_practice)
        self.add_widget(self.practice_btn)
        
        # Кнопка "Последние результаты"
        self.results_btn = Button(
            text='Последние результаты',
            size_hint=(None, None),
            size=(button_width, button_height),
            pos=(Window.width // 2 - button_width // 2, start_y - 2 * (button_height + button_spacing)),
            font_size=24,
            background_color=(0.2, 0.6, 0.8, 1)
        )
        self.results_btn.bind(on_press=self.on_results)
        self.add_widget(self.results_btn)
        
        # Кнопка "Выход"
        self.exit_btn = Button(
            text='Выход',
            size_hint=(None, None),
            size=(button_width, button_height),
            pos=(Window.width // 2 - button_width // 2, start_y - 3 * (button_height + button_spacing)),
            font_size=24,
            background_color=(0.8, 0.2, 0.2, 1)
        )
        self.exit_btn.bind(on_press=self.on_exit)
        self.add_widget(self.exit_btn)
        
        # Обновление позиции логотипа при изменении размера окна
        Window.bind(on_resize=self.on_window_resize)
    
    def on_window_resize(self, window, width, height):
        """Обновление позиции логотипа при изменении размера окна"""
        self.logo.pos = (width - 220, 20)
        
        # Обновление позиций кнопок
        button_width = 300
        button_height = 60
        button_spacing = 20
        start_y = height // 2 + 100
        
        self.training_btn.pos = (width // 2 - button_width // 2, start_y)
        self.practice_btn.pos = (width // 2 - button_width // 2, start_y - (button_height + button_spacing))
        self.results_btn.pos = (width // 2 - button_width // 2, start_y - 2 * (button_height + button_spacing))
        self.exit_btn.pos = (width // 2 - button_width // 2, start_y - 3 * (button_height + button_spacing))
    
    def on_training(self, instance):
        """Обработка нажатия кнопки Обучение"""
        # Будет реализовано позже
        print("Обучение - будет реализовано позже")
    
    def on_practice(self, instance):
        """Обработка нажатия кнопки Практика"""
        app = App.get_running_app()
        if hasattr(app, 'show_practice_menu'):
            app.show_practice_menu()
    
    def on_results(self, instance):
        """Обработка нажатия кнопки Последние результаты"""
        app = App.get_running_app()
        if hasattr(app, 'show_results_window'):
            app.show_results_window()
    
    def on_exit(self, instance):
        """Обработка нажатия кнопки Выход"""
        App.get_running_app().stop()


