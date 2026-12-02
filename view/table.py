import numpy as np
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QAbstractItemView,
    QHeaderView,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

COLUMNS = ["q_A", "Ω_A", "q_B", "Ω_B", "Ω"]
ELLIPSIS = "..."
EDGE_ROWS = 3  # rows shown at the top and at the bottom


class Table(QWidget):
    """Table of microstate counts for systems A and B."""

    def __init__(self, parent=None):
        super().__init__(parent)

        self.table = QTableWidget(0, len(COLUMNS))
        self.table.setHorizontalHeaderLabels(COLUMNS)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.verticalHeader().setVisible(False)
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)

        layout = QVBoxLayout(self)
        layout.addWidget(self.table)

    def populate(self, data):
        """Fill the table with an abbreviated view of a 2D array.

        Shows the first three rows, the middle three (odd row count) or
        four (even row count), and the last three. A row of ellipses marks
        each place where rows were skipped. With six or fewer rows, every
        row is shown.
        """
        data = np.asarray(data)
        if data.ndim != 2 or data.shape[1] != len(COLUMNS):
            raise ValueError(f"expected a 2D array with {len(COLUMNS)} columns, got shape {data.shape}")

        n = data.shape[0]
        if n <= 2 * EDGE_ROWS:
            shown = list(range(n))
        else:
            middle_count = 3 if n % 2 else 4
            middle_start = (n - middle_count) // 2
            shown = sorted(
                set(range(EDGE_ROWS))
                | set(range(middle_start, middle_start + middle_count))
                | set(range(n - EDGE_ROWS, n))
            )

        # Table rows: an array row index, or None for a row of ellipses.
        # Ellipses go only where rows were actually skipped, so with 7-10
        # rows the three sections touch and every row shows.
        rows = []
        for i in shown:
            if rows and i != rows[-1] + 1:
                rows.append(None)
            rows.append(i)

        self.table.setRowCount(len(rows))
        for table_row, i in enumerate(rows):
            for col in range(len(COLUMNS)):
                text = ELLIPSIS if i is None else _format(data[i, col])
                item = QTableWidgetItem(text)
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(table_row, col, item)


def _format(value):
    """Integers in full; other numbers to six significant figures."""
    if isinstance(value, (np.integer, int)):
        return str(int(value))
    if isinstance(value, (np.floating, float)) and float(value).is_integer() and abs(value) < 1e15:
        return str(int(value))
    return f"{value:.6g}"
