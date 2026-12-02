from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QMainWindow, QVBoxLayout, QWidget

from view.graph import Graph
from view.table import Table
from view.widget_panel import WidgetPanel


class MainWindow(QMainWindow):
    def __init__(self, app):
        super().__init__()
        self.app = app
        # Native dark theme (Qt 6.8+); widgets created afterward inherit it
        self.app.styleHints().setColorScheme(Qt.ColorScheme.Dark)

        self.setWindowTitle("Einstein Solids")
        self.resize(1200, 700)

        self.widget_panel = WidgetPanel()
        self.table = Table()
        self.graph = Graph()

        # Left column: controls on top, table below
        left_layout = QVBoxLayout()
        left_layout.addWidget(self.widget_panel)
        left_layout.addWidget(self.table, stretch=1)

        # Left column beside the graph, graph taking most of the width
        main_layout = QHBoxLayout()
        main_layout.addLayout(left_layout, stretch=1)
        main_layout.addWidget(self.graph, stretch=2)

        central = QWidget()
        central.setLayout(main_layout)
        self.setCentralWidget(central)
