import math

from kivy.uix.widget import Widget
from kivy.graphics import Color, Line, Ellipse

from render.scale import HeightScale

class VerticalRadar(Widget):

    def __init__(self, azimuth_radar, **kwargs):
        super().__init__(**kwargs)

        self.azimuth_radar = azimuth_radar
        self.scale = HeightScale()

    def redraw(self):

        self.canvas.clear()

        cx = self.center_x
        bottom = self.y + 60
        top = self.top - 40

        radius = min(self.width, self.height) * 0.8

        # СЕТКА И ПОЛУДУГА
        with self.canvas:

            Color(0,0.8,0)
            Line(circle=(cx,bottom,radius,0,180),width=2)

        # ШКАЛА ВЫСОТ
        self.scale.draw(self.canvas,
                        self.x+40,
                        self.right-40,
                        top,
                        bottom)

        # ЦЕЛИ
        for idx,t in enumerate(self.azimuth_radar.targets.targets):

            a = math.radians(t.angle)

            # позиция
            h = (t.radius / 260) * (top-bottom)
            x = cx + math.cos(a) * radius
            y = bottom + h

            # захват цели
            if idx == self.azimuth_radar.locked:
                size = 10
                Color(1,1,0)
            else:
                size = 6
                Color(0,1,0)

            Ellipse(pos=(x-size/2,y-size/2), size=(size,size))
