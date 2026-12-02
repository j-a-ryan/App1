from PySide6.QtCore import Qt
from PySide6.QtWidgets import QComboBox, QLabel, QSlider, QVBoxLayout, QWidget

EXAMPLES = ["Schroeder 2.9", "Schroeder 2.10", "Schroeder 2.11"]


class WidgetPanel(QWidget):
    """Controls: example selector, total-energy slider, and spike readout."""

    def __init__(self, parent=None):
        super().__init__(parent)

        self.combo_box = QComboBox()
        self.combo_box.addItems(EXAMPLES)

        self.slider_label = QLabel("Total Energy")
        self.slider = QSlider(Qt.Orientation.Horizontal)
        self.slider.setRange(0, 100)

        self.spike_label = QLabel()
        self.set_spike_percent(0)

        layout = QVBoxLayout(self)
        layout.addWidget(self.combo_box)
        layout.addWidget(self.slider_label)
        layout.addWidget(self.slider)
        layout.addWidget(self.spike_label)

    def set_spike_percent(self, percent):
        """Show what percentage (0-100) of the area is in the spike."""
        percent = min(max(percent, 0), 100)
        self.spike_label.setText(f"{percent:.1f} % of the area is in the spike")
