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
from tools import ToolManager


class MainWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Mini Paint QPainter")
        self.resize(1200, 800)

        self.tool_manager = ToolManager()

        self.setup_ui()

    def setup_ui(self):

        main_layout = QVBoxLayout()

        self.paint_area = PaintArea()
        self.paint_area.tool_manager = self.tool_manager

        # ===== TOOLBAR =====
        toolbar_layout = QHBoxLayout()

        self.clear_button = QPushButton("Limpar")
        self.clear_button.clicked.connect(self.clear_canvas)
        toolbar_layout.addWidget(self.clear_button)

        self.color_button = QPushButton("Cor")
        self.color_button.clicked.connect(self.choose_color)
        toolbar_layout.addWidget(self.color_button)

        self.pen_button = QPushButton("Lápis")
        self.pen_button.clicked.connect(self.activate_pen)
        toolbar_layout.addWidget(self.pen_button)

        self.eraser_button = QPushButton("Borracha")
        self.eraser_button.clicked.connect(self.activate_eraser)
        toolbar_layout.addWidget(self.eraser_button)

        self.undo_button = QPushButton("Desfazer")
        self.undo_button.clicked.connect(self.undo)
        toolbar_layout.addWidget(self.undo_button)

        toolbar_layout.addStretch()

        main_layout.addLayout(toolbar_layout)

        # ===== SLIDER =====
        self.width_slider = QSlider(Qt.Horizontal)
        self.width_slider.setMinimum(1)
        self.width_slider.setMaximum(30)
        self.width_slider.setValue(4)
        self.width_slider.valueChanged.connect(self.change_pen_width)

        main_layout.addWidget(self.width_slider)

        # ===== CANVAS =====
        main_layout.addWidget(self.paint_area)

        self.setLayout(main_layout)

        self.update_buttons()

    # ===== FUNCTIONS =====

    def change_pen_width(self, value):
        self.paint_area.tool_manager.pen_tool.width = value

    def clear_canvas(self):
        self.paint_area.strokes.clear()
        self.paint_area.current_stroke.clear()
        self.paint_area.update()

    def choose_color(self):
        color = QColorDialog.getColor()

        if color.isValid():
            self.paint_area.tool_manager.pen_tool.color = color

    def activate_pen(self):
        self.paint_area.tool_manager.set_pen_tool()
        self.update_buttons()

    def activate_eraser(self):
        self.paint_area.tool_manager.set_eraser_tool()
        self.update_buttons()

    def update_buttons(self):

        if self.paint_area.tool_manager.current_tool.name == "pen":
            self.pen_button.setStyleSheet("background-color: lightblue")
            self.eraser_button.setStyleSheet("")
        else:
            self.eraser_button.setStyleSheet("background-color: lightblue")
            self.pen_button.setStyleSheet("")

    def undo(self):
        if self.paint_area.strokes:
            self.paint_area.strokes.pop()
            self.paint_area.update()