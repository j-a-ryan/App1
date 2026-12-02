import matplotlib.pyplot as plt
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from PySide6.QtGui import QPalette
from PySide6.QtWidgets import QSizePolicy, QVBoxLayout, QWidget


class Graph(QWidget):
    """Embedded Matplotlib plot of Omega versus q_A."""

    def __init__(self, parent=None):
        super().__init__(parent)

        # Dark Matplotlib style to match the Qt dark theme; the figure
        # background takes the window color so the plot blends in.
        with plt.style.context("dark_background"):
            self.figure = Figure(layout="constrained")
            self.figure.set_facecolor(self.palette().window().color().name())
            self.axes = self.figure.add_subplot()
            self.axes.set_facecolor(self.palette().base().color().name())

        self.canvas = FigureCanvasQTAgg(self.figure)
        self.canvas.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        # Matplotlib gives the canvas a white palette, which shows as a thin
        # edge at fractional display scaling; use the dark window color instead.
        self.canvas.setPalette(QPalette(self.palette().window().color()))

        self.axes.set_box_aspect(1)  # keep the plot area square
        self.axes.set_xlabel(r"$q_A$")
        self.axes.set_ylabel(r"$\Omega$")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.canvas)
