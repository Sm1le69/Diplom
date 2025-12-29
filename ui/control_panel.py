from kivy.uix.floatlayout import FloatLayout
from kivy.uix.button import Button

class ControlPanel(FloatLayout):

    def __init__(self, radar, **kwargs):
        super().__init__(**kwargs)

        self.radar = radar
        self.size_hint_x = None
        self.width = 200

        self.create_buttons()

    def create_buttons(self):

        names = ["ФАЗ","СДЦ","ПН","СЕРВ","ЗАХВАТ"]
        y = 450

        for n in names:
            btn = Button(
                text=n,
                size_hint=(None,None),
                size=(160,55),
                pos=(20,y),
                background_normal="",
                background_color=(0,0.2,0,1)
            )

            btn.bind(on_press=lambda btn,mode=n: self.on_click(mode))
            self.add_widget(btn)

            y -= 70

    def on_click(self, mode):

        if mode == "ЗАХВАТ":
            self.radar.lock_nearest_target()
            return

        self.radar.modes.toggle(mode)
        if mode == "СДЦ":
            self.radar.targets.filters.sdc_enabled ^= True

