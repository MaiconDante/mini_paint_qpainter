from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPainter, QPen
from PySide6.QtCore import Qt


class PaintArea(QWidget):

    def __init__(self):
        super().__init__()

        self.setMinimumSize(800, 600)

        # histórico de strokes (IMUTÁVEIS)
        self.strokes = []

        # stroke atual
        self.current_stroke = []

        self.last_point = None

        self.tool_manager = None  # será injetado pela MainWindow

        self.background_color = Qt.white

    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setRenderHint(QPainter.Antialiasing)

        painter.fillRect(self.rect(), self.background_color)

        # desenha histórico
        for stroke in self.strokes:
            for line in stroke:

                start, end, color, width = line

                pen = QPen(color)
                pen.setWidth(width)
                pen.setCapStyle(Qt.RoundCap)

                painter.setPen(pen)
                painter.drawLine(start, end)

        # desenha atual
        for line in self.current_stroke:

            start, end, color, width = line

            pen = QPen(color)
            pen.setWidth(width)
            pen.setCapStyle(Qt.RoundCap)

            painter.setPen(pen)
            painter.drawLine(start, end)

    def mousePressEvent(self, event):

        if event.button() == Qt.LeftButton:

            self.current_stroke = []

            self.last_point = event.position().toPoint()

    def mouseMoveEvent(self, event):

        if not (event.buttons() & Qt.LeftButton):
            return

        current_point = event.position().toPoint()

        tool = self.tool_manager.current_tool

        # define estado FIXO da linha
        color = tool.color
        width = tool.width

        # borracha = usa cor de fundo
        if tool.name == "eraser":
            color = self.background_color

        if self.last_point is not None:

            self.current_stroke.append(
                (self.last_point, current_point, color, width)
            )

        self.last_point = current_point
        self.update()

    def mouseReleaseEvent(self, event):

        if event.button() == Qt.LeftButton:

            if self.current_stroke:
                self.strokes.append(self.current_stroke)

            self.current_stroke = []
            self.last_point = None
