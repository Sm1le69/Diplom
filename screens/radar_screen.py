from kivy.uix.floatlayout import FloatLayout

from core.session import TrainingSession
from ui.training_panel import TrainingPanel
from ui.left_panel import LeftPanel
from render.vertical_radar import VerticalRadar

class RadarScreen(FloatLayout):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.session = TrainingSession()

        self.left = LeftPanel()
        self.add_widget(self.left)

        self.vertical = VerticalRadar(self.left.radar,
                     size_hint=(None,None),
                     size=(1050,800),
                     pos=(420,100))
        self.add_widget(self.vertical)

        self.session.start(self.left.radar.targets)
        
        # Обновление вертикального радара
        from kivy.clock import Clock
        Clock.schedule_interval(lambda dt: self.vertical.redraw(), 1/60)

        self.panel = TrainingPanel(self.session)
        self.add_widget(self.panel)
