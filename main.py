from kivy.app import App
from kivy.core.window import Window
from kivy.uix.floatlayout import FloatLayout
from screens.main_menu import MainMenu
from screens.practice_menu import PracticeMenu
from screens.results_window import ResultsWindow
from screens.radar_screen_new import RadarScreenNew
from screens.results_screen import ResultsScreen

Window.size = (1920, 1080)
Window.fullscreen = "auto"


class RadarApp(App):
    """Главное приложение с управлением экранами"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.current_screen = None
        self.practice_data = None  # Данные практики (группа, фамилия, помехи)
    
    def build(self):
        """Инициализация приложения"""
        # Создаём корневой контейнер
        root = FloatLayout()
        self.root = root
        
        self.show_main_menu()
        return root
    
    def show_main_menu(self):
        """Показать главное меню"""
        if self.current_screen:
            self.root.clear_widgets()
        
        self.current_screen = MainMenu()
        self.root.add_widget(self.current_screen)
    
    def show_practice_menu(self):
        """Показать меню практики"""
        if self.current_screen:
            self.root.clear_widgets()
        
        self.current_screen = PracticeMenu()
        self.root.add_widget(self.current_screen)
    
    def show_results_window(self):
        """Показать окно результатов поверх текущего экрана"""
        # Не очищаем текущий экран, показываем поверх
        results_window = ResultsWindow()
        self.root.add_widget(results_window)
        self.current_results_window = results_window
    
    def start_practice(self, group, surname, selected_noises):
        """Начать практику с заданными параметрами"""
        self.practice_data = {
            'group': group,
            'surname': surname,
            'noises': selected_noises
        }
        
        # Переход к экрану радара
        if self.current_screen:
            self.root.clear_widgets()
        
        self.current_screen = RadarScreenNew(self.practice_data)
        self.root.add_widget(self.current_screen)
    
    def show_results_screen(self, practice_session):
        """Показать экран результатов после завершения практики"""
        if self.current_screen:
            self.root.clear_widgets()
        
        self.current_screen = ResultsScreen(practice_session)
        self.root.add_widget(self.current_screen)


if __name__ == "__main__":
    RadarApp().run()
