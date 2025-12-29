from kivy.graphics import Color, Line
from kivy.uix.widget import Widget

class HeightScale(Widget):

    def draw(self, canvas, left, right, top, bottom):

        lines = [0,2,4,6,8,10]   # км

        with canvas:
            Color(0,0.8,0)

            for i,h in enumerate(lines):
                y = bottom + (i/(len(lines)-1)) * (top-bottom)

                Line(points=[left,y,right,y], width=1)
