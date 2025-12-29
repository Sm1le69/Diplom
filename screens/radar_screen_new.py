from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
from kivy.core.window import Window
from kivy.clock import Clock
from kivy.app import App

from render.cartesian_grid import CartesianGrid
from render.ppi_radar import PPIRadar
from ui.control_panel_new import ControlPanelNew
from ui.data_table import DataTable
from logic.target_generator import TargetGenerator
from logic.practice_session import PracticeSession
import math


class RadarScreenNew(FloatLayout):
    """Новый экран радара с полным интерфейсом"""
    
    def __init__(self, practice_data=None, **kwargs):
        super().__init__(**kwargs)
        
        self.practice_data = practice_data or {}
        self.practice_session = PracticeSession(
            practice_data.get('group', '000000'),
            practice_data.get('surname', ''),
            practice_data.get('noises', [])
        )
        
        # Генерация целей
        self.target_generator = TargetGenerator(num_targets=4)
        self.targets = self.target_generator.generate_targets()
        self.practice_session.start(self.targets)
        
        # Счётчик измерений
        self.measurement_count = 0
        
        # Размеры экрана
        screen_width = Window.width
        screen_height = Window.height
        
        # 1. Декартова координатная сетка (левая часть ~60%)
        grid_width = int(screen_width * 0.6)
        grid_height = int(screen_height * 0.7)  # 70% высоты, остальное для таблицы
        
        self.cartesian_grid = CartesianGrid(
            size_hint=(None, None),
            size=(grid_width, grid_height),
            pos=(0, screen_height * 0.3)
        )
        self.cartesian_grid.set_targets(self.targets)
        self.add_widget(self.cartesian_grid)
        
        # Показатели углов в левом верхнем углу сетки
        self.angle_label = Label(
            text='YM: 0.0°\nAZ: 0.0°',
            size_hint=(None, None),
            size=(200, 60),
            pos=(10, screen_height * 0.3 + grid_height - 70),
            font_size=18,
            color=(1, 1, 1, 1),
            halign='left',
            valign='top'
        )
        self.angle_label.bind(texture_size=self.angle_label.setter('size'))
        self.add_widget(self.angle_label)
        
        # 2. Радиолокационный индикатор PPI (правая верхняя часть)
        # Делаем его ближе по размеру к реальному (высокий круг)
        ppi_width = int(screen_width * 0.25)
        ppi_height = int(screen_height * 0.55)
        ppi_x = grid_width + 20
        ppi_y = screen_height * 0.45
        
        self.ppi_radar = PPIRadar(
            size_hint=(None, None),
            size=(ppi_width, ppi_height),
            pos=(ppi_x, ppi_y)
        )
        # Преобразование целей для PPI
        ppi_targets = [
            {
                'azimuth': t['azimuth'],
                'range': t['range']
            }
            for t in self.targets
        ]
        self.ppi_radar.set_targets(ppi_targets)
        self.add_widget(self.ppi_radar)
        
        # 4. Нижняя панель данных
        table_height = int(screen_height * 0.3)
        self.data_table = DataTable(
            size_hint=(None, None),
            size=(grid_width, table_height),
            pos=(0, 0)
        )
        self.add_widget(self.data_table)
        
        # 3. Панель управления (справа от PPI радара на серой панели)
        # Занимает всю оставшуюся ширину справа от радара и всю высоту экрана
        # Добавляем в конце, чтобы была видна поверх всех элементов
        control_x = ppi_x + ppi_width + 10  # Справа от PPI радара
        # Убеждаемся, что панель управления не выходит за границы экрана
        control_width = max(200, screen_width - control_x - 10)  # Минимум 200px, максимум до края экрана
        control_height = screen_height  # Вся высота экрана
        control_y = 0  # Начинается снизу экрана
        
        # Создаем панель управления справа от радара
        self.control_panel = ControlPanelNew(
            size_hint=(None, None),
            size=(control_width, control_height),
            pos=(control_x, control_y)
        )
        # Добавляем панель управления последней, чтобы она была видна поверх всех элементов
        self.add_widget(self.control_panel)
        
        # Принудительно вызываем redraw после добавления панели
        Clock.schedule_once(lambda dt: self.control_panel.redraw(), 0.1)
        
        # Обработка клавиатуры для управления радаром
        self._keyboard = Window.request_keyboard(self._keyboard_closed, self)
        self._keyboard.bind(on_key_down=self._on_keyboard_down)
        self._keyboard.bind(on_key_up=self._on_keyboard_up)
        
        # Обновление интерфейса
        Clock.schedule_interval(self.update, 1/60)
        
        # Проверка завершения (когда все цели измерены)
        Clock.schedule_interval(self.check_completion, 0.5)
    
    def update(self, dt):
        """Обновление интерфейса"""
        # Обновление показателей углов
        self.angle_label.text = f"YM: {self.cartesian_grid.current_elevation:.1f}°\nAZ: {self.cartesian_grid.current_azimuth:.1f}°"
        
        # Передача текущего азимута радара в декартову сетку для фильтрации целей
        self.cartesian_grid.set_radar_azimuth(self.ppi_radar.current_azimuth)
        
        # Обновление панели управления
        self.control_panel.update_angles(
            self.cartesian_grid.current_azimuth,
            self.cartesian_grid.current_elevation
        )
    
    def on_touch_move(self, touch):
        """Обработка движения мыши по сетке"""
        if self.cartesian_grid.collide_point(*touch.pos):
            self.cartesian_grid.update_angles_from_mouse(touch.x, touch.y)
        return super().on_touch_move(touch)
    
    def on_touch_down(self, touch):
        """Обработка клика по сетке для записи координат цели"""
        if touch.button == 'left' and self.cartesian_grid.collide_point(*touch.pos):
            # Преобразование координат
            x_coord, y_coord = self.cartesian_grid.pixel_to_coords(touch.x, touch.y)
            
            # Поиск ближайшей цели
            nearest_target = None
            min_distance = float('inf')
            
            for target in self.targets:
                distance = math.sqrt(
                    (target['x'] - x_coord)**2 + (target['y'] - y_coord)**2
                )
                if distance < min_distance:
                    min_distance = distance
                    nearest_target = target
            
            if nearest_target and min_distance < 5:  # Порог для определения цели
                # Проверка, не измерена ли уже эта цель
                target_id = nearest_target['id']
                already_measured = any(
                    m.get('target_id') == target_id 
                    for m in self.practice_session.user_measurements
                )
                
                if not already_measured:
                    # Добавление измерения
                    self.measurement_count += 1
                    
                    # Вычисление параметров
                    azimuth = self.cartesian_grid.current_azimuth
                    range_km = nearest_target['range']
                    height_km = nearest_target['height']
                    angle = self.cartesian_grid.current_elevation
                    
                    # Добавление в сессию
                    self.practice_session.add_measurement(
                        target_id,
                        x_coord,
                        y_coord,
                        azimuth,
                        range_km,
                        height_km,
                        angle
                    )
                    
                    # Добавление в таблицу
                    from datetime import datetime
                    time_str = datetime.now().strftime('%H:%M:%S')
                    self.data_table.add_measurement(
                        self.measurement_count,
                        time_str,
                        azimuth,
                        range_km,
                        height_km,
                        angle
                    )
                    
                    # Визуальное отображение на сетке
                    self.cartesian_grid.add_user_measurement(x_coord, y_coord)
        
        return super().on_touch_down(touch)
    
    def _keyboard_closed(self):
        """Закрытие клавиатуры"""
        self._keyboard.unbind(on_key_down=self._on_keyboard_down)
        self._keyboard.unbind(on_key_up=self._on_keyboard_up)
        self._keyboard = None
    
    def _on_keyboard_down(self, keyboard, keycode, text, modifiers):
        """Обработка нажатия клавиши"""
        if keycode[1] == 'left':
            self.ppi_radar.rotate_left()
            return True
        elif keycode[1] == 'right':
            self.ppi_radar.rotate_right()
            return True
        return False
    
    def _on_keyboard_up(self, keyboard, keycode):
        """Обработка отпускания клавиши"""
        if keycode[1] in ['left', 'right']:
            self.ppi_radar.stop_rotation()
            return True
        return False
    
    def check_completion(self, dt):
        """Проверка завершения практики"""
        # Проверяем, измерены ли все цели
        measured_targets = set()
        for measurement in self.practice_session.user_measurements:
            measured_targets.add(measurement.get('target_id'))
        
        if len(measured_targets) >= len(self.targets):
            # Все цели измерены - завершаем практику
            self.finish_practice()
            return False  # Остановить проверку
    
    def finish_practice(self):
        """Завершение практики и переход к экрану результатов"""
        self.practice_session.finish()
        
        # Переход к экрану результатов
        app = App.get_running_app()
        if hasattr(app, 'show_results_screen'):
            app.show_results_screen(self.practice_session)

