from typing import Self

from PySide6.QtGui import QFont
from PySide6.QtWidgets import QLabel

from PyQtBuilder.QWidgetBuilder import QWidgetBuilder


# noinspection PyTypeChecker
class QLabelBuilder(QWidgetBuilder):

    def __init__(self):
        super().__init__()

        control: QLabel = QLabel()
        self._widget = control

    def setText(self, text: str) -> Self:
        widget: QLabel = self._widget
        widget.setText(text)
        return self

    def setFont(self, font: QFont) -> Self:
        widget: QLabel = self._widget
        widget.setFont(font)
        return self

    def build(self) -> QLabel:
        widget: QLabel = self._widget
        return widget
