from PySide6.QtWidgets import QWidget
from PySide6.QtGui import (
    QPainter,
    QPen
)
from PySide6.QtCore import Qt
from tools import PenTool

class PaintArea(QWidget):

    def __init__(self):
        super().__init__()

        self.setMinimumSize(
            800,
            600
        )

        # Guarda linhas desenhadas
        self.lines = []

        # Último ponto mouse
        self.last_point = None

        self.pen_tool = PenTool()

        # Ferramenta atual
        self.current_tool = "pen"

    def paintEvent(self, event):

        painter = QPainter(self)

        painter.fillRect(
            self.rect(),
            Qt.white
        )

        pen = QPen()

        pen.setWidth(
            self.pen_tool.width
        )

        if self.current_tool == "eraser":

            pen.setColor(Qt.white)

        else:

            pen.setColor(
            self.pen_tool.color
        )

        pen.setCapStyle(
            Qt.RoundCap
        )

        painter.setPen(pen)

        # Desenha todas linhas
        for line in self.lines:

            start_point, end_point = line

            painter.drawLine(
                start_point,
                end_point
            )

    def mousePressEvent(self, event):

        if event.button() == Qt.LeftButton:

            self.last_point = (
                event.position().toPoint()
            )

    def mouseMoveEvent(self, event):

        if event.buttons() & Qt.LeftButton:

            current_point = (
                event.position().toPoint()
            )

            # Guarda linha
            self.lines.append(
                (
                    self.last_point,
                    current_point
                )
            )

            # Atualiza último ponto
            self.last_point = current_point

            # Atualiza tela
            self.update()

    def mouseReleaseEvent(self, event):

        if event.button() == Qt.LeftButton:

            self.last_point = None
