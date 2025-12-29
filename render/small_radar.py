from kivy.graphics import Color, Line, Ellipse
from kivy.uix.widget import Widget
from kivy.clock import Clock
import math

from logic.scanner import AzimuthScanner
from logic.targets import TargetManager
from logic.noise import NoiseGenerator
from logic.radar_modes import RadarModes
from render.echoes import EchoRenderer

class SmallRadar(Widget):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.scanner = AzimuthScanner()
        self.targets = TargetManager()
        self.noise = NoiseGenerator()
        self.echo = EchoRenderer()
        self.modes = RadarModes()
        self.locked = None

        Clock.schedule_interval(self.update_radar, 1/60)

    def update_radar(self, dt):

        self.scanner.update()
        self.visible_targets = self.targets.update()
        self.redraw()

    def redraw(self):

        self.canvas.clear()

        r = min(self.width,self.height) * 0.45
        cx = self.center_x
        cy = self.center_y

        self.noise.generate(r)

        # Обновляем видимые цели, если они еще не обновлены
        if not hasattr(self, 'visible_targets'):
            self.visible_targets = self.targets.update()

        with self.canvas:

            # фон радара
            Color(0, 0, 0)
            Ellipse(pos=(cx-r, cy-r), size=(r*2,r*2))

            # сетка
            Color(0, 0.9, 0)
            Line(circle=(cx,cy,r))
            Line(points=[cx-r, cy, cx+r, cy])
            Line(points=[cx, cy-r, cx, cy+r])

            # шум
            Color(0, 0.3, 0)
            for x,y in self.noise.points:
                Ellipse(pos=(cx+x, cy+y), size=(1.5,1.5))

            # эхо целей (используем видимые цели)
            self.echo.draw_targets(self.canvas, cx, cy, self.visible_targets, self.locked, self.targets.targets)

            # луч сканера
            vx,vy = self.scanner.vector()
            Color(0,1,0)
            Line(points=[cx, cy,
                          cx + vx*r,
                          cy + vy*r],
                         width=2)

    def lock_nearest_target(self):
        """Захватывает ближайшую к сканеру цель"""
        # Обновляем список видимых целей
        visible_targets = self.targets.update()
        
        if not visible_targets:
            self.locked = None
            return
        
        # Получаем угол сканера
        scanner_angle = self.scanner.angle
        
        # Находим ближайшую цель по углу
        min_diff = 360
        nearest_idx = None
        
        for i, target in enumerate(self.targets.targets):
            if target in visible_targets:
                # Вычисляем разницу углов
                angle_diff = abs(target.angle - scanner_angle)
                if angle_diff > 180:
                    angle_diff = 360 - angle_diff
                
                if angle_diff < min_diff:
                    min_diff = angle_diff
                    nearest_idx = i
        
        # Если нашли цель в пределах 30 градусов, захватываем её
        if nearest_idx is not None and min_diff < 30:
            self.locked = nearest_idx
            self.modes.selected_target = nearest_idx
        else:
            self.locked = None
