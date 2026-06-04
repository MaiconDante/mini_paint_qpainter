from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QSlider,
    QColorDialog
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

        toolbar_layout = QHBoxLayout()

        # Botão limpar
        self.clear_button = QPushButton(
            "Limpar"
        )
        self.clear_button.clicked.connect(
            self.clear_canvas
        )
        toolbar_layout.addWidget(
            self.clear_button
        )
        # Botão escolher cor
        self.color_button = QPushButton(
            "Cor"
        )
        self.color_button.clicked.connect(
            self.choose_color
        )
        toolbar_layout.addWidget(
            self.color_button
        )
        self.pen_button = QPushButton(
            "Lápis"
        )
        self.eraser_button = QPushButton(
            "Borracha"
        )
        self.pen_button.clicked.connect(
            self.activate_pen
        )
        self.eraser_button.clicked.connect(
            self.activate_eraser
        )
        toolbar_layout.addWidget(
            self.pen_button
        )

        toolbar_layout.addWidget(
            self.eraser_button
        )
        toolbar_layout.addStretch()
        main_layout.addLayout(
            toolbar_layout
        )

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

        self.paint_area.tool_manager.pen_tool.width = value

    def clear_canvas(self):

        self.paint_area.lines.clear()

        self.paint_area.update()

    def choose_color(self):

        color = QColorDialog.getColor()

        if color.isValid():

            self.paint_area.tool_manager.pen_tool.color = color
    
    def activate_pen(self):

        self.paint_area.tool_manager.set_pen_tool()


    def activate_eraser(self):

        self.paint_area.tool_manager.set_eraser_tool()
        