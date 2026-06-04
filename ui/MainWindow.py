from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel
)
from PySide6.QtCore import Qt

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
        title = QLabel(
            "Mini Paint QPainter"
        )
        title.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title)

        self.setLayout(main_layout)
        