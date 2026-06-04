from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
)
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

        main_layout.addWidget(
            self.paint_area
        )

        self.setLayout(main_layout)
        