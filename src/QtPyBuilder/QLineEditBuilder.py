from typing import Self

from PySide6.QtWidgets import QLineEdit

from QtPyBuilder.QWidgetBuilder import QWidgetBuilder


# noinspection PyTypeChecker

class QLineEditBuilder(QWidgetBuilder):

    def __init__(self):
        super().__init__()

        widget: QLineEdit = QLineEdit()
        self._widget = widget

    def setPlaceholderText(self, text: str) -> Self:
        widget: QLineEdit = self._widget
        widget.setPlaceholderText(text)
        return self

    def setText(self, text: str) -> Self:
        widget: QLineEdit = self._widget
        widget.setText(text)
        return self

    def setReadOnly(self, readOnly: bool) -> Self:
        widget: QLineEdit = self._widget
        widget.setReadOnly(readOnly)
        return self
