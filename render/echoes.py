from kivy.graphics import Color, Ellipse, Line
import math

class EchoRenderer:

    def draw_targets(self, canvas, cx, cy, targets, locked=None, all_targets=None):
        """
        Отрисовка целей
        targets - список видимых целей для отрисовки
        locked - индекс захваченной цели в полном списке all_targets
        all_targets - полный список всех целей (для определения захвата)
        """
        if all_targets is None:
            all_targets = targets

        for i, t in enumerate(targets):
            # Определяем, захвачена ли эта цель
            is_locked = False
            if locked is not None and all_targets:
                try:
                    target_idx = all_targets.index(t)
                    is_locked = (target_idx == locked)
                except ValueError:
                    pass

            # трасса
            Color(0,0.8,0)
            for j in range(len(t.trail)-1):
                x1,y1 = t.trail[j]
                x2,y2 = t.trail[j+1]
                Line(points=[cx+x1, cy+y1, cx+x2, cy+y2], width=1)

            # объект
            x = t.radius * math.cos(math.radians(t.angle))
            y = t.radius * math.sin(math.radians(t.angle))

            if is_locked:
                Color(1,1,0)   # подсветка захвата
                size = 10
            else:
                Color(0,1,0)
                size = 6

            Ellipse(pos=(cx+x-size/2, cy+y-size/2),
                    size=(size, size))
