from tools import PenTool
from tools import EraserTool

class ToolManager:

    def __init__(self):

        self.pen_tool = PenTool()
        self.eraser_tool = EraserTool()

        self.current_tool = (
            self.pen_tool
        )

    def set_pen_tool(self):

        self.current_tool = (
            self.pen_tool
        )

    def set_eraser_tool(self):

        self.current_tool = (
            self.eraser_tool
        )
        