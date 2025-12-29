from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label

from render.small_radar import SmallRadar

class LeftPanel(FloatLayout):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.size_hint_x = None
        self.width = 360

        self.add_labels()

        self.radar = SmallRadar(
            size_hint=(None,None),
            size=(280,280),
            pos=(40,140)
        )

        self.add_widget(self.radar)

    def add_labels(self):

        az_label = Label(
            text="АЗИМУТ",
            color=(0,1,0,1),
            font_size=24,
            pos=(40,440)
        )
        self.add_widget(az_label)

        cu_label = Label(
            text="ЦУ",
            color=(0,1,0,1),
            font_size=24,
            pos=(40,50)
        )
        self.add_widget(cu_label)
