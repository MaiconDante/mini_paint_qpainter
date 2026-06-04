from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QSlider
)
from PySide6.QtCore import Qt
from widgets import PaintArea

class MainWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            "Mini Paint QPainter"
        )
        self.resize(1200, 800)
        self.setup_ui()

    def setup_ui(self):

        main_layout = QVBoxLayout()

        self.paint_area = PaintArea()
        self.width_slider = QSlider(
            Qt.Horizontal
        )
        self.width_slider.setMinimum(1)
        self.width_slider.setMaximum(30)
        self.width_slider.setValue(4)
        self.width_slider.valueChanged.connect(
            self.change_pen_width
        )

        main_layout.addWidget(
            self.width_slider
        )

        main_layout.addWidget(
            self.paint_area
        )

        self.setLayout(main_layout)

    def change_pen_width(self, value):

        self.paint_area.pen_width = value
        