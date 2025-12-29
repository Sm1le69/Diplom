from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label

class TrainingPanel(FloatLayout):

    def __init__(self, session, **kwargs):
        super().__init__(**kwargs)

        self.session = session

        self.info = Label(
            color=(0,1,0,1),
            font_size=22,
            pos=(20,20)
        )
        self.add_widget(self.info)

        self.update_text()

    def update_text(self):

        self.info.text = (
            f"Уровень: {self.session.level}\n"
            f"Захвачено: {self.session.assessment.locked_count}\n"
            f"Пропущено: {self.session.assessment.missed_targets}\n"
            f"Оценка: {self.session.assessment.score()}"
        )
