from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.graphics import Color, Rectangle


class DataTable(FloatLayout):
    """Нижняя панель данных с таблицей измерений"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        # Цвета
        self.bg_color = (1, 1, 1, 1)  # Белый фон
        self.text_color = (0, 0, 0, 1)  # Чёрный текст
        self.header_color = (0.9, 0.9, 0.9, 1)  # Светло-серый для заголовков
        
        # Данные измерений
        self.measurements = []
        
        self.bind(size=self.redraw, pos=self.redraw)
        self.redraw()
    
    def redraw(self, *args):
        """Перерисовка таблицы"""
        self.canvas.before.clear()
        
        with self.canvas.before:
            # Фон
            Color(*self.bg_color)
            Rectangle(pos=self.pos, size=self.size)
        
        # Очистка виджетов
        self.clear_widgets()
        
        # Заголовки таблицы
        headers = ['ID', 'Время', 'Азимут', 'Дальность, км', 'Высота, км', 'Угол, °']
        header_height = 40
        col_width = self.width / len(headers)
        
        for i, header in enumerate(headers):
            header_label = Label(
                text=header,
                size_hint=(None, None),
                size=(col_width, header_height),
                pos=(self.x + i * col_width, self.y + self.height - header_height),
                font_size=14,
                color=self.text_color,
                bold=True
            )
            header_label.bind(texture_size=header_label.setter('size'))
            self.add_widget(header_label)
        
        # Область прокрутки для данных
        scroll = ScrollView(
            size_hint=(None, None),
            size=(self.width, self.height - header_height),
            pos=(self.x, self.y)
        )
        
        self.data_layout = GridLayout(
            cols=len(headers),
            size_hint_y=None,
            spacing=[1, 1]
        )
        self.data_layout.bind(minimum_height=self.data_layout.setter('height'))
        
        scroll.add_widget(self.data_layout)
        self.add_widget(scroll)
        
        # Отображение данных
        self.update_data()
    
    def add_measurement(self, measurement_id, time, azimuth, range_km, height_km, angle_deg):
        """Добавление измерения в таблицу"""
        self.measurements.append({
            'id': measurement_id,
            'time': time,
            'azimuth': azimuth,
            'range': range_km,
            'height': height_km,
            'angle': angle_deg
        })
        self.update_data()
    
    def update_data(self):
        """Обновление отображения данных"""
        self.data_layout.clear_widgets()
        
        headers = ['ID', 'Время', 'Азимут', 'Дальность, км', 'Высота, км', 'Угол, °']
        col_width = self.width / len(headers)
        
        for measurement in self.measurements:
            # ID
            id_label = Label(
                text=str(measurement['id']),
                size_hint_y=None,
                height=35,
                font_size=12,
                color=self.text_color
            )
            self.data_layout.add_widget(id_label)
            
            # Время
            time_label = Label(
                text=measurement['time'],
                size_hint_y=None,
                height=35,
                font_size=12,
                color=self.text_color
            )
            self.data_layout.add_widget(time_label)
            
            # Азимут
            azimuth_label = Label(
                text=f"{measurement['azimuth']:.1f}",
                size_hint_y=None,
                height=35,
                font_size=12,
                color=self.text_color
            )
            self.data_layout.add_widget(azimuth_label)
            
            # Дальность
            range_label = Label(
                text=f"{measurement['range']:.2f}",
                size_hint_y=None,
                height=35,
                font_size=12,
                color=self.text_color
            )
            self.data_layout.add_widget(range_label)
            
            # Высота
            height_label = Label(
                text=f"{measurement['height']:.2f}",
                size_hint_y=None,
                height=35,
                font_size=12,
                color=self.text_color
            )
            self.data_layout.add_widget(height_label)
            
            # Угол
            angle_label = Label(
                text=f"{measurement['angle']:.1f}",
                size_hint_y=None,
                height=35,
                font_size=12,
                color=self.text_color
            )
            self.data_layout.add_widget(angle_label)
    
    def clear_data(self):
        """Очистка данных"""
        self.measurements = []
        self.update_data()


